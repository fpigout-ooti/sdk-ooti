"""The hand-written entry point layered over the generated client.

``Ooti`` performs the OOTI login flow, discovers organization/team context,
refreshes the access token on expiry, and exposes the generated
``AuthenticatedClient`` for use with the generated ``api`` functions.
"""

from __future__ import annotations

import os
from typing import Any

import httpx

from ._auth import JWTAuth
from ._client import AuthenticatedClient
from .errors import AuthenticationError, NotConnectedError

DEFAULT_BASE_URL = "https://api.ooti.co"

_TOKEN_AUTH_PATH = "/api/v1/token-auth/"  # noqa: S105  (URL path, not a secret)
_TOKEN_REFRESH_PATH = "/api/v1/token-refresh/"  # noqa: S105  (URL path, not a secret)
_MEMBERSHIP_PATH = "/api/v1/organizations/membership/"


class Ooti:
    """Authenticated session against the OOTI API.

    Two authentication modes are supported:

    * **JWT** (interactive) — pass ``email`` and ``password``; ``connect()``
      logs in, stores the ``access``/``refresh`` tokens, and discovers the
      organization and teams. The access token is refreshed automatically on a
      401.
    * **API token** (integrations) — pass ``api_token``; ``connect()`` simply
      prepares a client that sends ``X-API-Token`` on each request.

    Credentials fall back to the ``OOTI_EMAIL`` / ``OOTI_PASSWORD`` environment
    variables when not given explicitly.
    """

    def __init__(
        self,
        email: str | None = None,
        password: str | None = None,
        *,
        api_token: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._api_token = api_token
        self._email = email or os.environ.get("OOTI_EMAIL")
        self._password = password or os.environ.get("OOTI_PASSWORD")

        self.access_token: str | None = None
        self.refresh_token: str | None = None
        self.org_pk: int | None = None
        self.teams: list[dict[str, Any]] = []
        self.orguser_pk: int | None = None

        self._client: AuthenticatedClient | None = None

    # -- public API ---------------------------------------------------------

    def connect(self) -> Ooti:
        """Authenticate and prepare the client. Returns ``self`` for chaining."""
        if self._api_token is not None:
            self._client = AuthenticatedClient(
                base_url=self.base_url,
                token=self._api_token,
                prefix="",
                auth_header_name="X-API-Token",
                timeout=httpx.Timeout(self.timeout),
            )
            return self

        if not self._email or not self._password:
            raise AuthenticationError(
                "Provide email/password (or set OOTI_EMAIL/OOTI_PASSWORD), or pass api_token."
            )

        self._login()
        self._client = AuthenticatedClient(
            base_url=self.base_url,
            token=self.access_token or "",
            prefix="JWT",
            timeout=httpx.Timeout(self.timeout),
            httpx_args={"auth": JWTAuth(self)},
        )
        self._discover_org()
        return self

    @property
    def client(self) -> AuthenticatedClient:
        """The generated client, ready to pass to ``api`` functions."""
        if self._client is None:
            raise NotConnectedError("Call connect() before using the client.")
        return self._client

    @property
    def can_refresh(self) -> bool:
        return self.refresh_token is not None

    def refresh(self) -> bool:
        """Refresh the access token. Returns ``True`` on success."""
        if not self.refresh_token:
            return False
        response = httpx.post(
            f"{self.base_url}{_TOKEN_REFRESH_PATH}",
            json={"refresh": self.refresh_token},
            headers={"Accept": "application/json"},
            timeout=self.timeout,
        )
        if response.status_code != 200:
            return False
        self.access_token = response.json().get("access")
        return self.access_token is not None

    # -- internals ----------------------------------------------------------

    def _login(self) -> None:
        response = httpx.post(
            f"{self.base_url}{_TOKEN_AUTH_PATH}",
            json={"username": self._email, "password": self._password},
            headers={"Accept": "application/json"},
            timeout=self.timeout,
        )
        if response.status_code != 200:
            raise AuthenticationError(
                "Login failed; check your OOTI credentials.",
                status_code=response.status_code,
            )
        payload = response.json()
        self.access_token = payload.get("access")
        self.refresh_token = payload.get("refresh")
        if not self.access_token:
            raise AuthenticationError(
                "Login response did not contain an access token.",
                status_code=response.status_code,
            )

    def _discover_org(self) -> None:
        response = httpx.get(
            f"{self.base_url}{_MEMBERSHIP_PATH}",
            params={"selected_org": "true"},
            headers={
                "Authorization": f"JWT {self.access_token}",
                "Accept": "application/json",
            },
            timeout=self.timeout,
        )
        if response.status_code != 200:
            raise AuthenticationError(
                "Could not load organization membership.",
                status_code=response.status_code,
            )
        organizations = response.json().get("organizations") or []
        if not organizations:
            return
        org = organizations[0]
        self.org_pk = org.get("id")
        self.teams = [
            {"id": team.get("id"), "title": team.get("title")} for team in org.get("teams", [])
        ]
        # ``orguser`` may be returned either as a bare pk or a nested object.
        orguser = org.get("orguser")
        if isinstance(orguser, dict):
            orguser = orguser.get("id")
        self.orguser_pk = orguser or org.get("orguser_pk")
