"""Unit tests for the SDK facade, with all HTTP mocked via respx."""

from __future__ import annotations

import httpx
import pytest
import respx

from ooti import AuthenticationError, NotConnectedError, Ooti

BASE = "https://api.ooti.co"
TOKEN_AUTH = f"{BASE}/api/v1/token-auth/"
TOKEN_REFRESH = f"{BASE}/api/v1/token-refresh/"
MEMBERSHIP = f"{BASE}/api/v1/organizations/membership/"
CLIENTS = f"{BASE}/api/v1/clients/list/1/"


def _mock_login(router: respx.Router, *, access: str = "acc", refresh: str = "ref") -> None:
    router.post(TOKEN_AUTH).mock(
        return_value=httpx.Response(200, json={"access": access, "refresh": refresh})
    )


def _mock_membership(router: respx.Router) -> None:
    router.get(MEMBERSHIP).mock(
        return_value=httpx.Response(
            200,
            json={
                "organizations": [
                    {
                        "id": 1,
                        "orguser": 42,
                        "teams": [
                            {"id": 10, "title": "Team A"},
                            {"id": 11, "title": "Team B"},
                        ],
                    }
                ]
            },
        )
    )


@respx.mock
def test_connect_logs_in_and_discovers_org() -> None:
    _mock_login(respx.mock)
    _mock_membership(respx.mock)

    ooti = Ooti("me@example.com", "secret").connect()

    assert ooti.access_token == "acc"
    assert ooti.refresh_token == "ref"
    assert ooti.org_pk == 1
    assert ooti.orguser_pk == 42
    assert ooti.teams == [
        {"id": 10, "title": "Team A"},
        {"id": 11, "title": "Team B"},
    ]


@respx.mock
def test_orguser_pk_normalized_when_nested() -> None:
    _mock_login(respx.mock)
    respx.get(MEMBERSHIP).mock(
        return_value=httpx.Response(
            200,
            json={"organizations": [{"id": 1, "orguser": {"id": 42}, "teams": []}]},
        )
    )

    ooti = Ooti("me@example.com", "secret").connect()

    assert ooti.orguser_pk == 42


@respx.mock
def test_login_failure_raises_with_status() -> None:
    respx.post(TOKEN_AUTH).mock(return_value=httpx.Response(400, json={"detail": "bad"}))

    with pytest.raises(AuthenticationError) as exc:
        Ooti("me@example.com", "wrong").connect()

    assert exc.value.status_code == 400


def test_missing_credentials_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OOTI_EMAIL", raising=False)
    monkeypatch.delenv("OOTI_PASSWORD", raising=False)
    with pytest.raises(AuthenticationError):
        Ooti(base_url=BASE).connect()  # no email/password, no api_token


@respx.mock
def test_jwt_header_sent_on_request() -> None:
    _mock_login(respx.mock)
    _mock_membership(respx.mock)
    route = respx.get(CLIENTS).mock(return_value=httpx.Response(200, json={"results": []}))

    ooti = Ooti("me@example.com", "secret").connect()
    ooti.client.get_httpx_client().get("/api/v1/clients/list/1/")

    assert route.calls.last.request.headers["Authorization"] == "JWT acc"


@respx.mock
def test_auto_refresh_on_401_then_retry() -> None:
    _mock_login(respx.mock)
    _mock_membership(respx.mock)
    respx.post(TOKEN_REFRESH).mock(return_value=httpx.Response(200, json={"access": "acc2"}))
    route = respx.get(CLIENTS).mock(
        side_effect=[
            httpx.Response(401, json={"detail": "expired"}),
            httpx.Response(200, json={"results": []}),
        ]
    )

    ooti = Ooti("me@example.com", "secret").connect()
    response = ooti.client.get_httpx_client().get("/api/v1/clients/list/1/")

    assert response.status_code == 200
    assert ooti.access_token == "acc2"
    assert route.calls.last.request.headers["Authorization"] == "JWT acc2"


@respx.mock
def test_refresh_failure_leaves_401() -> None:
    _mock_login(respx.mock)
    _mock_membership(respx.mock)
    respx.post(TOKEN_REFRESH).mock(return_value=httpx.Response(401))
    respx.get(CLIENTS).mock(return_value=httpx.Response(401, json={"detail": "expired"}))

    ooti = Ooti("me@example.com", "secret").connect()
    response = ooti.client.get_httpx_client().get("/api/v1/clients/list/1/")

    assert response.status_code == 401
    assert ooti.access_token == "acc"  # unchanged


@respx.mock
def test_api_token_mode_uses_header_and_skips_login() -> None:
    login_route = respx.post(TOKEN_AUTH)
    route = respx.get(CLIENTS).mock(return_value=httpx.Response(200, json={"results": []}))

    ooti = Ooti(api_token="tok-123", base_url=BASE).connect()
    ooti.client.get_httpx_client().get("/api/v1/clients/list/1/")

    assert not login_route.called
    assert route.calls.last.request.headers["X-API-Token"] == "tok-123"


def test_client_before_connect_raises() -> None:
    with pytest.raises(NotConnectedError):
        _ = Ooti("me@example.com", "secret").client
