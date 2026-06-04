"""CLI tests using Typer's CliRunner with all HTTP mocked via respx.

These exercise the dynamic command machinery (path args, query options, and
JSON ``--data`` bodies parsed into models) rather than every generated command.
"""

from __future__ import annotations

import httpx
import pytest
import respx
from ooti_cli.main import _clean_name, _disambiguate, app
from typer.testing import CliRunner

BASE = "https://api.ooti.co"
runner = CliRunner()


@pytest.fixture(autouse=True)
def _env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OOTI_EMAIL", "me@example.com")
    monkeypatch.setenv("OOTI_PASSWORD", "secret")
    monkeypatch.setenv("OOTI_BASE_URL", BASE)


def _mock_auth(router: respx.Router) -> None:
    router.post(f"{BASE}/api/v1/token-auth/").mock(
        return_value=httpx.Response(200, json={"access": "acc", "refresh": "ref"})
    )
    router.get(f"{BASE}/api/v1/organizations/membership/").mock(
        return_value=httpx.Response(
            200, json={"organizations": [{"id": 1, "orguser": 7, "teams": []}]}
        )
    )


def test_clean_name_maps_modules_to_verbs() -> None:
    # module names are already collapsed by the generator (clients_list, ...)
    assert _clean_name("clients", "clients_list") == "list"
    assert _clean_name("clients", "clients_create") == "create"
    assert _clean_name("clients", "clients_retrieve") == "get"
    assert _clean_name("clients", "clients_partial_update") == "update"
    assert _clean_name("clients", "clients_destroy") == "delete"
    assert _clean_name("clients", "clients_group_list") == "group-list"
    assert _clean_name("integrations", "integrations_tokens_update") == "tokens-replace"


def test_clean_name_preserves_by_disambiguator() -> None:
    assert _clean_name("projects", "projects_list_by_team") == "list-by-team"
    expected = "resources-get-by-id"
    assert _clean_name("integrations", "integrations_resources_retrieve_by_id") == expected


def test_disambiguate_uses_path_params_not_numbers() -> None:
    names = [("list", ["org_pk"]), ("list", ["org_pk", "team_pk"])]
    assert _disambiguate(names) == ["list-by-org", "list-by-org-team"]
    # unique names are left untouched
    assert _disambiguate([("create", ["org_pk"])]) == ["create"]


def test_no_duplicate_or_numbered_commands() -> None:
    result = runner.invoke(app, ["projects", "--help"])
    assert result.exit_code == 0
    assert "list-list" not in result.output
    assert "-2" not in result.output


def test_help_lists_all_groups() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    for group in ("clients", "projects", "invoices", "phases", "timelogs", "integrations"):
        assert group in result.output


def test_operation_help_shows_path_and_query() -> None:
    result = runner.invoke(app, ["clients", "list", "--help"])
    assert result.exit_code == 0
    assert "org_pk" in result.output
    assert "--page" in result.output


@respx.mock
def test_login() -> None:
    _mock_auth(respx.mock)
    result = runner.invoke(app, ["login"])
    assert result.exit_code == 0, result.output
    assert "org_pk=1" in result.output


@respx.mock
def test_list_operation_with_query_param() -> None:
    _mock_auth(respx.mock)
    route = respx.get(f"{BASE}/api/v1/clients/list/1/").mock(
        return_value=httpx.Response(200, json={"count": 0, "results": []})
    )
    result = runner.invoke(app, ["clients", "list", "1", "--page", "2"])
    assert result.exit_code == 0, result.output
    assert "HTTP 200" in result.output
    assert route.calls.last.request.url.params["page"] == "2"


@respx.mock
def test_body_operation_parses_model() -> None:
    _mock_auth(respx.mock)
    route = respx.post(f"{BASE}/api/v1/phases/toggle/").mock(
        return_value=httpx.Response(200, json={"ok": True})
    )
    result = runner.invoke(
        app, ["phases", "toggle-create", "--data", '{"type": "project", "obj_id": 1}']
    )
    assert result.exit_code == 0, result.output
    assert "HTTP 200" in result.output
    assert b"project" in route.calls.last.request.content


@respx.mock
def test_create_requires_data() -> None:
    _mock_auth(respx.mock)
    result = runner.invoke(app, ["clients", "create", "1"])
    assert result.exit_code != 0
    assert "data" in result.output.lower()


@respx.mock
def test_login_auth_failure_exits_nonzero() -> None:
    respx.post(f"{BASE}/api/v1/token-auth/").mock(return_value=httpx.Response(400))
    result = runner.invoke(app, ["login"])
    assert result.exit_code == 1
    assert "Authentication failed" in result.output
