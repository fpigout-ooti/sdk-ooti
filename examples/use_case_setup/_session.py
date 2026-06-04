"""Shared helpers for the use-case walkthrough scripts.

Every step is a standalone script. Run one from this directory, e.g.::

    cd examples/use_case_setup
    uv run python 3_projects.py

Set credentials in the environment (or a local ``.env``) first::

    OOTI_EMAIL=you@example.com
    OOTI_PASSWORD=secret
    # optional, defaults to https://api.ooti.co
    OOTI_BASE_URL=https://api.ooti.co

These scripts create real data in the connected organization, so point them at a
test/staging account.
"""

from __future__ import annotations

import datetime
import json
import os
import sys
from typing import Any

try:  # python-dotenv is optional; the scripts also read plain env vars
    from dotenv import load_dotenv

    load_dotenv()
except ModuleNotFoundError:
    pass

from ooti import DEFAULT_BASE_URL, AuthenticationError, Ooti


def connect() -> Ooti:
    """Connect using env credentials and return the session (or exit on failure)."""
    base_url = os.environ.get("OOTI_BASE_URL", DEFAULT_BASE_URL)
    try:
        ooti = Ooti(base_url=base_url).connect()
    except AuthenticationError as exc:
        sys.exit(f"Authentication failed: {exc}")
    print(f"Connected. org_pk={ooti.org_pk}, teams={[t['id'] for t in ooti.teams]}")
    return ooti


def api_date(value: datetime.date | None = None) -> str:
    """Format a date the way the OOTI API expects: ``DD-MM-YYYY``.

    The OpenAPI schema declares these fields as ISO (``format: date``), so the
    generated models serialize a ``datetime.date`` as ``YYYY-MM-DD`` — which the
    API rejects. Passing a pre-formatted string is serialized verbatim instead.
    """
    return (value or datetime.date.today()).strftime("%d-%m-%Y")


def team_pk(ooti: Ooti) -> int:
    """Return the first team id discovered for the organization."""
    if not ooti.teams:
        sys.exit("No teams found for this organization.")
    return int(ooti.teams[0]["id"])


def created_id(response: Any) -> int | None:
    """Best-effort extraction of the ``id`` from a create response body."""
    if not response.content:
        return None
    try:
        return json.loads(response.content).get("id")
    except ValueError:
        return None


def first_id(response: Any) -> int | None:
    """Return the ``id`` of the first item in a paginated list response."""
    if not response.content:
        return None
    try:
        results = json.loads(response.content).get("results") or []
    except ValueError:
        return None
    return results[0].get("id") if results else None


def show(label: str, response: Any) -> None:
    """Print a labelled status line and the response body (JSON when possible)."""
    print(f"\n# {label}  ->  HTTP {response.status_code}")
    body = response.content  # the SDK Response exposes raw bytes, not ``.text``
    if not body:
        return
    try:
        print(json.dumps(json.loads(body), indent=2, default=str))
    except ValueError:  # non-JSON body (e.g. an HTML 500 page) - show a snippet
        text = body.decode("utf-8", "replace") if isinstance(body, bytes | bytearray) else str(body)
        print(text[:1000])
