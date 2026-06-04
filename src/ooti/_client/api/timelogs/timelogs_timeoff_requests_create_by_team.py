from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.time_off_request import TimeOffRequest
from ...models.time_off_request_request import TimeOffRequestRequest
from ...types import Response


def _get_kwargs(
    team_pk: int,
    *,
    body: TimeOffRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/timelogs/timeoff-requests/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TimeOffRequest | None:
    if response.status_code == 201:
        response_201 = TimeOffRequest.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | TimeOffRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: TimeOffRequestRequest,
) -> Response[Any | TimeOffRequest]:
    r"""Create a time-off request

     Submit a new time-off request for a team member.

    The request specifies a time-off type, start and end dates, and duration. It enters a validation
    workflow where designated validators can approve or reject it.

    **Initial state depends on `org.timeoff_drafts_enabled`:**
    - `timeoff_drafts_enabled=true`: request is saved as a **draft** (`is_draft=true`) and must be
    explicitly submitted via `PATCH { \"is_draft\": false }` before managers can act on it.
    - `timeoff_drafts_enabled=false`: request is submitted immediately (`is_draft=false`) and appears in
    the manager's approval queue.

    **Request type preconditions:**
    - RTT: requires `org.rtt_enabled=true` and `orguser.rtt_enabled=true`
    - Recuperation: requires `org.recuperation_enabled=true` and `orguser.recuperation_enabled=true`
    - Balance tracking: requires `org.timeoff_balances_enabled=true`

    **Business rules:**
    - Duration must not exceed available balance (if balance tracking is enabled for the time-off type).
    - Date ranges must not overlap with existing approved requests.
    - Balance deduction happens at **approval** (`is_validated=true`), not at submission.

    Args:
        team_pk (int):
        body (TimeOffRequestRequest): Main serializer used in existing code, inheriting both
            balance and timeoff request logic.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimeOffRequest]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: TimeOffRequestRequest,
) -> Any | TimeOffRequest | None:
    r"""Create a time-off request

     Submit a new time-off request for a team member.

    The request specifies a time-off type, start and end dates, and duration. It enters a validation
    workflow where designated validators can approve or reject it.

    **Initial state depends on `org.timeoff_drafts_enabled`:**
    - `timeoff_drafts_enabled=true`: request is saved as a **draft** (`is_draft=true`) and must be
    explicitly submitted via `PATCH { \"is_draft\": false }` before managers can act on it.
    - `timeoff_drafts_enabled=false`: request is submitted immediately (`is_draft=false`) and appears in
    the manager's approval queue.

    **Request type preconditions:**
    - RTT: requires `org.rtt_enabled=true` and `orguser.rtt_enabled=true`
    - Recuperation: requires `org.recuperation_enabled=true` and `orguser.recuperation_enabled=true`
    - Balance tracking: requires `org.timeoff_balances_enabled=true`

    **Business rules:**
    - Duration must not exceed available balance (if balance tracking is enabled for the time-off type).
    - Date ranges must not overlap with existing approved requests.
    - Balance deduction happens at **approval** (`is_validated=true`), not at submission.

    Args:
        team_pk (int):
        body (TimeOffRequestRequest): Main serializer used in existing code, inheriting both
            balance and timeoff request logic.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimeOffRequest
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: TimeOffRequestRequest,
) -> Response[Any | TimeOffRequest]:
    r"""Create a time-off request

     Submit a new time-off request for a team member.

    The request specifies a time-off type, start and end dates, and duration. It enters a validation
    workflow where designated validators can approve or reject it.

    **Initial state depends on `org.timeoff_drafts_enabled`:**
    - `timeoff_drafts_enabled=true`: request is saved as a **draft** (`is_draft=true`) and must be
    explicitly submitted via `PATCH { \"is_draft\": false }` before managers can act on it.
    - `timeoff_drafts_enabled=false`: request is submitted immediately (`is_draft=false`) and appears in
    the manager's approval queue.

    **Request type preconditions:**
    - RTT: requires `org.rtt_enabled=true` and `orguser.rtt_enabled=true`
    - Recuperation: requires `org.recuperation_enabled=true` and `orguser.recuperation_enabled=true`
    - Balance tracking: requires `org.timeoff_balances_enabled=true`

    **Business rules:**
    - Duration must not exceed available balance (if balance tracking is enabled for the time-off type).
    - Date ranges must not overlap with existing approved requests.
    - Balance deduction happens at **approval** (`is_validated=true`), not at submission.

    Args:
        team_pk (int):
        body (TimeOffRequestRequest): Main serializer used in existing code, inheriting both
            balance and timeoff request logic.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimeOffRequest]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: TimeOffRequestRequest,
) -> Any | TimeOffRequest | None:
    r"""Create a time-off request

     Submit a new time-off request for a team member.

    The request specifies a time-off type, start and end dates, and duration. It enters a validation
    workflow where designated validators can approve or reject it.

    **Initial state depends on `org.timeoff_drafts_enabled`:**
    - `timeoff_drafts_enabled=true`: request is saved as a **draft** (`is_draft=true`) and must be
    explicitly submitted via `PATCH { \"is_draft\": false }` before managers can act on it.
    - `timeoff_drafts_enabled=false`: request is submitted immediately (`is_draft=false`) and appears in
    the manager's approval queue.

    **Request type preconditions:**
    - RTT: requires `org.rtt_enabled=true` and `orguser.rtt_enabled=true`
    - Recuperation: requires `org.recuperation_enabled=true` and `orguser.recuperation_enabled=true`
    - Balance tracking: requires `org.timeoff_balances_enabled=true`

    **Business rules:**
    - Duration must not exceed available balance (if balance tracking is enabled for the time-off type).
    - Date ranges must not overlap with existing approved requests.
    - Balance deduction happens at **approval** (`is_validated=true`), not at submission.

    Args:
        team_pk (int):
        body (TimeOffRequestRequest): Main serializer used in existing code, inheriting both
            balance and timeoff request logic.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimeOffRequest
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            body=body,
        )
    ).parsed
