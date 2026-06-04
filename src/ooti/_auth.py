"""httpx auth flow that injects the JWT and refreshes it on 401."""

from __future__ import annotations

from collections.abc import Generator
from typing import TYPE_CHECKING

import httpx

if TYPE_CHECKING:
    from ._facade import Ooti


class JWTAuth(httpx.Auth):
    """Attach ``Authorization: JWT <access>`` and retry once after a refresh.

    Reads the current access token from the facade on every request so a
    refresh performed elsewhere is picked up immediately. On a 401 it asks the
    facade to refresh and replays the request a single time.
    """

    requires_response_body = True

    def __init__(self, ooti: Ooti) -> None:
        self._ooti = ooti

    def sync_auth_flow(
        self, request: httpx.Request
    ) -> Generator[httpx.Request, httpx.Response, None]:
        request.headers["Authorization"] = f"JWT {self._ooti.access_token}"
        response = yield request
        if response.status_code == 401 and self._ooti.can_refresh and self._ooti.refresh():
            request.headers["Authorization"] = f"JWT {self._ooti.access_token}"
            yield request
