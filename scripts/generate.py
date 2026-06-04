#!/usr/bin/env python
"""Regenerate the vendored OOTI client from the OpenAPI spec.

The generated code lives at ``src/ooti/_client`` and is committed to the
repository. It is machine-produced and must never be hand-edited: change the
spec at ``spec/openapi-client.yaml`` (the source of truth) and rerun this
script.

Usage:
    uv run python scripts/generate.py
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec" / "openapi-client.yaml"
CONFIG = ROOT / "spec" / "codegen.config.yaml"
OUTPUT = ROOT / "src" / "ooti" / "_client"

# drf-spectacular emits three identical request-body content types
# (application/json, x-www-form-urlencoded, multipart/form-data). That makes
# openapi-python-client produce a degenerate ``X | X | X`` union and drop an
# import. The SDK only needs JSON, so we collapse request bodies to
# application/json in a throwaway copy of the spec before generating. The
# committed spec stays faithful to what the API publishes.
_HTTP_METHODS = {"get", "put", "post", "delete", "patch", "options", "head", "trace"}


def _normalize_request_bodies(spec: dict) -> None:
    for path_item in (spec.get("paths") or {}).values():
        if not isinstance(path_item, dict):
            continue
        for method, operation in path_item.items():
            if method not in _HTTP_METHODS or not isinstance(operation, dict):
                continue
            content = (operation.get("requestBody") or {}).get("content")
            if not isinstance(content, dict) or "application/json" not in content:
                continue
            for media_type in list(content):
                if media_type != "application/json":
                    del content[media_type]


# The OOTI API does not honor its own schema's ``required``/non-nullable
# contract: it routinely returns ``null`` (or omits) fields the spec marks as
# required and non-nullable. openapi-python-client then generates strict
# ``from_dict`` parsers that crash (e.g. ``Currency.from_dict(None)`` ->
# ``TypeError: 'NoneType' object is not iterable``) on real responses. We relax
# every component schema in a throwaway copy of the spec so the generator emits
# null-/missing-tolerant parsers. The committed spec stays faithful to what the
# API publishes.
_SCHEMA_GROUP_KEYS = ("allOf", "anyOf", "oneOf")


def _make_nullable(schema: dict) -> dict:
    """Return *schema* permitting ``null`` (OpenAPI 3.0 ``nullable``).

    A bare ``$ref`` cannot carry sibling keywords in 3.0, so it is wrapped in an
    ``allOf`` first; everything else just gains ``nullable: true``.
    """
    if not isinstance(schema, dict) or schema.get("nullable") is True:
        return schema
    if "$ref" in schema and len(schema) == 1:
        return {"allOf": [{"$ref": schema["$ref"]}], "nullable": True}
    schema["nullable"] = True
    return schema


def _relax_schema(schema: object) -> None:
    """Recursively drop ``required`` and make every property/item nullable."""
    if not isinstance(schema, dict):
        return

    properties = schema.get("properties")
    if isinstance(properties, dict):
        if isinstance(schema.get("required"), list):
            del schema["required"]
        for name, child in list(properties.items()):
            properties[name] = _make_nullable(child)
            _relax_schema(properties[name])

    items = schema.get("items")
    if isinstance(items, dict):
        schema["items"] = _make_nullable(items)
        _relax_schema(schema["items"])

    for group_key in _SCHEMA_GROUP_KEYS:
        for member in schema.get(group_key) or []:
            _relax_schema(member)


def _relax_response_models(spec: dict) -> None:
    schemas = (spec.get("components") or {}).get("schemas")
    if isinstance(schemas, dict):
        for schema in schemas.values():
            _relax_schema(schema)


# openapi-python-client names each generated module after the operation's
# ``operationId``. drf-spectacular emits verbose ids that repeat the ``list/``
# URL segment (``clients_list_list``, ``clients_list_create``) and dedups
# colliding ids with a ``_2`` suffix. We rewrite the ids in the throwaway spec
# so the generated modules read ``clients_list`` / ``clients_create``, and we
# resolve the ``_2`` siblings (which differ only by path parameters) by suffixing
# the more specific endpoint, e.g. ``projects_list`` vs ``projects_list_by_team``.
def _collapse_operation_id(op_id: str) -> str:
    """Drop the redundant ``list`` URL segment before the trailing action."""
    if op_id.endswith("_list_list"):
        return op_id[: -len("_list_list")] + "_list"
    if op_id.endswith("_list_create"):
        return op_id[: -len("_list_create")] + "_create"
    return op_id


def _strip_pk(param: str) -> str:
    return param[:-3] if param.endswith("_pk") else param


def _rename_operations(spec: dict) -> None:
    # (operation, collapsed_id, path_params, document_order)
    operations: list[tuple[dict, str, list[str], int]] = []
    for path, path_item in (spec.get("paths") or {}).items():
        if not isinstance(path_item, dict):
            continue
        path_params = re.findall(r"\{(\w+)\}", path)
        for method, operation in path_item.items():
            if method not in _HTTP_METHODS or not isinstance(operation, dict):
                continue
            op_id = operation.get("operationId")
            if not isinstance(op_id, str):
                continue
            base = re.sub(r"_\d+$", "", op_id)  # drop the generator's dedup suffix
            collapsed = _collapse_operation_id(base)
            operations.append((operation, collapsed, path_params, len(operations)))

    groups: dict[str, list[tuple[dict, str, list[str], int]]] = {}
    for entry in operations:
        groups.setdefault(entry[1], []).append(entry)

    assigned: dict[int, str] = {}
    for collapsed, group in groups.items():
        if len(group) == 1:
            assigned[group[0][3]] = collapsed
            continue
        # Collision: the endpoint with the fewest path params keeps the clean
        # name; the rest are disambiguated by the path params they add.
        ordered = sorted(group, key=lambda e: (len(e[2]), e[3]))
        primary = ordered[0]
        assigned[primary[3]] = collapsed
        for _, _, params, order in ordered[1:]:
            extra = [p for p in params if p not in primary[2]] or params
            suffix = "_".join(_strip_pk(p) for p in extra)
            assigned[order] = f"{collapsed}_by_{suffix}" if suffix else collapsed

    seen: dict[str, int] = {}  # final guard against any residual duplicates
    for operation, _, _, order in operations:
        name = assigned[order]
        if name in seen:
            seen[name] += 1
            name = f"{name}_{seen[name]}"
        else:
            seen[name] = 1
        operation["operationId"] = name


def _normalized_spec(yaml: YAML) -> Path:
    with SPEC.open(encoding="utf-8") as fh:
        spec = yaml.load(fh)
    _normalize_request_bodies(spec)
    _relax_response_models(spec)
    _rename_operations(spec)
    tmp = Path(tempfile.mkdtemp(prefix="ooti-spec-")) / "openapi-client.yaml"
    with tmp.open("w", encoding="utf-8") as fh:
        yaml.dump(spec, fh)
    return tmp


def _generator() -> list[str]:
    """Resolve how to invoke openapi-python-client.

    Prefer the console script available inside the (uv) environment; fall back
    to a pinned ``uvx`` invocation so the script also works standalone.
    """
    console = shutil.which("openapi-python-client")
    if console:
        return [console]
    uvx = shutil.which("uvx")
    if uvx:
        return [uvx, "openapi-python-client@0.29.0"]
    raise SystemExit(
        "openapi-python-client not found. Install dev deps with `uv sync` or "
        "ensure `uvx` is on PATH."
    )


def main() -> int:
    if not SPEC.exists():
        raise SystemExit(f"Spec not found: {SPEC}")

    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.width = 4096
    normalized = _normalized_spec(yaml)

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    cmd = [
        *_generator(),
        "generate",
        "--path",
        str(normalized),
        "--config",
        str(CONFIG),
        "--meta",
        "none",
        "--output-path",
        str(OUTPUT),
        "--overwrite",
    ]
    print("Running:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=ROOT, check=False)  # noqa: S603  (trusted, fixed args)
    if result.returncode != 0:
        return result.returncode

    # Mark the generated package as typed.
    (OUTPUT / "py.typed").touch()
    print(f"Generated client at {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
