"""A Typer CLI that exposes *every* generated OOTI SDK operation.

The CLI is built by introspection: it walks ``ooti._client.api`` and registers
one command per operation (grouped by resource), wiring each operation's path
parameters, query parameters, and request-body model automatically. Request
bodies are passed as JSON via ``--data`` and parsed into the operation's model.
Each command reuses the generated request builder (``_get_kwargs``) but sends it
directly and prints the raw JSON response, so it stays usable against real
payloads that the generated response models would reject (e.g. a nominally
required nested field returned as ``null``).

Set credentials in the environment (or a local ``.env``)::

    OOTI_EMAIL=you@example.com
    OOTI_PASSWORD=secret
    # optional, defaults to https://api.ooti.co
    OOTI_BASE_URL=https://api.ooti.co

Then explore:

    uv run ooti-cli --help
    uv run ooti-cli login
    uv run ooti-cli clients --help
    uv run ooti-cli clients list 123 --page 1 --page-size 50
    uv run ooti-cli clients get 456
    uv run ooti-cli clients create 123 --data '{"name": "Acme"}'
    uv run ooti-cli phases toggle-create --data '{"type": "project", "obj_id": 1}'
"""

from __future__ import annotations

import enum
import importlib
import inspect
import json
import os
import pkgutil
import re
import types as pytypes
import typing
from collections.abc import Callable
from typing import Any

import typer
from dotenv import load_dotenv

from ooti import DEFAULT_BASE_URL, AuthenticationError, Ooti
from ooti._client import api as _api_pkg
from ooti._client.types import Unset

app = typer.Typer(help="Example CLI exposing every OOTI SDK operation.", no_args_is_help=True)


# --------------------------------------------------------------------------- #
# Connection helper
# --------------------------------------------------------------------------- #
def _connect() -> Ooti:
    load_dotenv()
    base_url = os.environ.get("OOTI_BASE_URL", DEFAULT_BASE_URL)
    try:
        return Ooti(base_url=base_url).connect()
    except AuthenticationError as exc:
        typer.secho(f"Authentication failed: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc


@app.command()
def login() -> None:
    """Verify credentials and show the discovered organization and teams."""
    ooti = _connect()
    typer.secho(f"Connected. org_pk={ooti.org_pk}", fg=typer.colors.GREEN)
    for team in ooti.teams:
        typer.echo(f"  team [{team['id']}] {team['title']}")


# --------------------------------------------------------------------------- #
# Type helpers for introspection
# --------------------------------------------------------------------------- #
def _real_type(annotation: Any) -> Any:
    """Strip ``Unset``/``None`` from a union and return the meaningful type."""
    if isinstance(annotation, pytypes.UnionType) or typing.get_origin(annotation) is typing.Union:
        args = [a for a in typing.get_args(annotation) if a not in (Unset, type(None))]
        return args[0] if args else str
    return annotation


def _cli_type(real: Any) -> Any:
    """Map a parameter type to one Typer/Click can parse on the command line."""
    if real in (int, str, bool, float):
        return real
    return str  # enums, models, lists -> accept a string and coerce at call time


def _coerce(value: Any, real: Any) -> Any:
    """Turn a CLI string into the value the generated function expects."""
    if isinstance(real, type) and issubclass(real, enum.Enum):
        return real(value)
    if hasattr(real, "from_dict"):
        return real.from_dict(json.loads(value))
    origin = typing.get_origin(real)
    if origin in (list, dict) or real in (list, dict):
        return json.loads(value)
    return value


def _print_response(response: Any) -> None:
    typer.echo(f"HTTP {response.status_code}", err=True)
    if response.content:
        try:
            typer.echo(json.dumps(json.loads(response.content), indent=2))
        except ValueError:
            typer.echo(response.text)


# --------------------------------------------------------------------------- #
# Dynamic command construction
# --------------------------------------------------------------------------- #
# Trailing token of a drf operationId -> a concise CLI verb.
_VERBS = {"list": "list", "create": "create", "retrieve": "get", "destroy": "delete"}


def _clean_name(group: str, op: str) -> str:
    """Turn ``clients_list_list`` into ``list``, ``clients_list_create`` into ``create``.

    The drf ``operationId`` is ``<resource-path-segments>_<action>``. We drop the
    redundant group prefix and the ``list`` URL segment that precedes list/create,
    then map the trailing action to a short verb. The generator's ``_2`` dedup
    suffix is stripped here and resolved later by :func:`_disambiguate`.
    """
    base = op[len(group) + 1 :] if op.startswith(group + "_") else op
    base = re.sub(r"_\d+$", "", base)  # drop generator dedup suffix (_2, _3, ...)

    # Preserve a ``_by_<params>`` disambiguator (e.g. ``list_by_team``) so the
    # verb mapping below still applies to the head (``retrieve`` -> ``get``).
    by_suffix = ""
    by_match = re.search(r"_by_[a-z_]+$", base)
    if by_match:
        by_suffix = "-" + by_match.group(0)[1:].replace("_", "-")
        base = base[: by_match.start()]

    tokens = base.split("_")

    if tokens[-2:] == ["partial", "update"]:
        verb, prefix = "update", tokens[:-2]  # PATCH
    elif tokens[-1] == "update":
        verb, prefix = "replace", tokens[:-1]  # PUT (kept distinct from PATCH)
    elif tokens[-1] in _VERBS:
        verb, prefix = _VERBS[tokens[-1]], tokens[:-1]
    else:
        verb, prefix = None, tokens

    if prefix and prefix[-1] == "list":  # ``.../list/`` segment is redundant with the verb
        prefix = prefix[:-1]

    parts = [*prefix, verb] if verb else prefix
    name = "-".join(parts) if parts else base
    return name + by_suffix


def _disambiguate(names: list[tuple[str, list[str]]]) -> list[str]:
    """Resolve name collisions using each operation's path parameters.

    Siblings that the generator split with a ``_2`` suffix differ only by their
    path parameters (e.g. ``{org_pk}`` vs ``{org_pk}/{team_pk}/``), so colliding
    names become ``list-by-org`` / ``list-by-org-team`` instead of ``list-2``.
    """
    counts: dict[str, int] = {}
    for name, _ in names:
        counts[name] = counts.get(name, 0) + 1

    resolved: list[str] = []
    for name, path_params in names:
        if counts[name] > 1 and path_params:
            suffix = "-".join(p[:-3] if p.endswith("_pk") else p for p in path_params)
            resolved.append(f"{name}-by-{suffix}")
        else:
            resolved.append(name)

    seen: dict[str, int] = {}  # final safety net for any remaining exact duplicates
    final: list[str] = []
    for name in resolved:
        if name in seen:
            seen[name] += 1
            final.append(f"{name}-{seen[name]}")
        else:
            seen[name] = 1
            final.append(name)
    return final


def _make_command(mod: Any) -> tuple[Callable[..., None], list[str]]:
    sync_detailed = mod.sync_detailed
    get_kwargs = mod._get_kwargs
    sig = inspect.signature(sync_detailed)

    path_params: list[tuple[str, Any]] = []
    query_params: list[tuple[str, Any]] = []
    body: tuple[Any, bool] | None = None
    new_params: list[inspect.Parameter] = []

    for name, param in sig.parameters.items():
        if name == "client":
            continue
        if name == "body":
            model = _real_type(param.annotation)
            required = param.default is inspect.Parameter.empty
            body = (model, required)
            label = getattr(model, "__name__", "body")
            new_params.append(
                inspect.Parameter(
                    "data",
                    inspect.Parameter.KEYWORD_ONLY,
                    default=typer.Option(
                        ... if required else None, "--data", help=f"JSON request body ({label})"
                    ),
                    annotation=str if required else str | None,
                )
            )
            continue
        is_path = param.default is inspect.Parameter.empty and param.kind in (
            inspect.Parameter.POSITIONAL_ONLY,
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
        )
        real = _real_type(param.annotation)
        if is_path:
            path_params.append((name, real))
            new_params.append(
                inspect.Parameter(
                    name,
                    inspect.Parameter.POSITIONAL_OR_KEYWORD,
                    default=typer.Argument(..., help=f"path: {name}"),
                    annotation=_cli_type(real),
                )
            )
        else:
            query_params.append((name, real))
            flag = f"--{name.replace('_', '-')}"
            new_params.append(
                inspect.Parameter(
                    name,
                    inspect.Parameter.KEYWORD_ONLY,
                    default=typer.Option(None, flag, help=f"query: {name}"),
                    annotation=_cli_type(real) | None,
                )
            )

    def command(**kwargs: Any) -> None:
        ooti = _connect()
        args = [kwargs[name] for name, _ in path_params]
        call_kwargs: dict[str, Any] = {}
        for name, real in query_params:
            value = kwargs.get(name)
            if value is not None:
                call_kwargs[name] = _coerce(value, real)
        if body is not None:
            model, required = body
            data = kwargs.get("data")
            if data is not None:
                call_kwargs["body"] = (
                    model.from_dict(json.loads(data))
                    if hasattr(model, "from_dict")
                    else json.loads(data)
                )
            elif required:
                raise typer.BadParameter("--data is required for this operation")
        # Reuse the generated request building (URL, query params, body serialization)
        # but send it directly: the generated ``sync_detailed`` would strict-parse the
        # response into a model, which raises on real-world payloads that omit or null
        # out nominally-required nested fields (e.g. ``currency_detail: null``).
        request_kwargs = get_kwargs(*args, **call_kwargs)
        response = ooti.client.get_httpx_client().request(**request_kwargs)
        _print_response(response)

    command.__signature__ = inspect.Signature(new_params)  # type: ignore[attr-defined]
    command.__annotations__ = {p.name: p.annotation for p in new_params}
    summary = (sync_detailed.__doc__ or "").strip().splitlines()
    command.__doc__ = summary[0] if summary else None
    return command, [name for name, _ in path_params]


def _register_operations() -> None:
    for group_info in sorted(pkgutil.iter_modules(_api_pkg.__path__), key=lambda m: m.name):
        group = group_info.name
        group_mod = importlib.import_module(f"ooti._client.api.{group}")
        sub = typer.Typer(help=f"{group} operations.", no_args_is_help=True)

        commands: list[Callable[..., None]] = []
        names: list[tuple[str, list[str]]] = []
        for op_info in sorted(pkgutil.iter_modules(group_mod.__path__), key=lambda m: m.name):
            mod = importlib.import_module(f"ooti._client.api.{group}.{op_info.name}")
            if not hasattr(mod, "sync_detailed"):
                continue
            try:
                command, path_params = _make_command(mod)
            except Exception as exc:  # noqa: BLE001 - keep the CLI usable if one op is odd
                typer.secho(f"skip {group}.{op_info.name}: {exc}", fg=typer.colors.YELLOW, err=True)
                continue
            commands.append(command)
            names.append((_clean_name(group, op_info.name), path_params))

        if not commands:
            continue
        for command, name in zip(commands, _disambiguate(names), strict=True):
            sub.command(name=name)(command)
        app.add_typer(sub, name=group)


_register_operations()


if __name__ == "__main__":
    app()
