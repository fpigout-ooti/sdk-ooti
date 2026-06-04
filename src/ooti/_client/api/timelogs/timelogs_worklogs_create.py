from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.worklog_input import WorklogInput
from ...models.worklog_input_request import WorklogInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    body: WorklogInputRequest,
    enter_hours_calendar: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["enter_hours_calendar"] = enter_hours_calendar

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/timelogs/worklogs/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WorklogInput | None:
    if response.status_code == 201:
        response_201 = WorklogInput.from_dict(response.json())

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
) -> Response[Any | WorklogInput]:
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
    body: WorklogInputRequest,
    enter_hours_calendar: str | Unset = UNSET,
) -> Response[Any | WorklogInput]:
    """Create a worklog

     Log work hours for a team member on a specific project and phase.

    **Required fields:** `orguser`, `project`, `date`, `hours`, `time_type`.

    **Optional fields:** `phase`, `area`, `zone`, `plan`, `annex`, `description`, `is_billable`.

    **Self-entry only:** `orguser` must be **your own** orguser ID (the authenticated user). This
    endpoint does not accept another member's ID. To create or update entries **on behalf of another
    team member** (weekly grid or bulk updates), use `POST /api/v1/timelogs/actions/{org_pk}/` instead.

    **Business rules:**
    - Hours are validated against the user's weekly limit.
    - The project must be active and the user must be assigned to it.
    - The phase must belong to the specified project.

    Args:
        team_pk (int):
        enter_hours_calendar (str | Unset):
        body (WorklogInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WorklogInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
        enter_hours_calendar=enter_hours_calendar,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: WorklogInputRequest,
    enter_hours_calendar: str | Unset = UNSET,
) -> Any | WorklogInput | None:
    """Create a worklog

     Log work hours for a team member on a specific project and phase.

    **Required fields:** `orguser`, `project`, `date`, `hours`, `time_type`.

    **Optional fields:** `phase`, `area`, `zone`, `plan`, `annex`, `description`, `is_billable`.

    **Self-entry only:** `orguser` must be **your own** orguser ID (the authenticated user). This
    endpoint does not accept another member's ID. To create or update entries **on behalf of another
    team member** (weekly grid or bulk updates), use `POST /api/v1/timelogs/actions/{org_pk}/` instead.

    **Business rules:**
    - Hours are validated against the user's weekly limit.
    - The project must be active and the user must be assigned to it.
    - The phase must belong to the specified project.

    Args:
        team_pk (int):
        enter_hours_calendar (str | Unset):
        body (WorklogInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WorklogInput
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        body=body,
        enter_hours_calendar=enter_hours_calendar,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: WorklogInputRequest,
    enter_hours_calendar: str | Unset = UNSET,
) -> Response[Any | WorklogInput]:
    """Create a worklog

     Log work hours for a team member on a specific project and phase.

    **Required fields:** `orguser`, `project`, `date`, `hours`, `time_type`.

    **Optional fields:** `phase`, `area`, `zone`, `plan`, `annex`, `description`, `is_billable`.

    **Self-entry only:** `orguser` must be **your own** orguser ID (the authenticated user). This
    endpoint does not accept another member's ID. To create or update entries **on behalf of another
    team member** (weekly grid or bulk updates), use `POST /api/v1/timelogs/actions/{org_pk}/` instead.

    **Business rules:**
    - Hours are validated against the user's weekly limit.
    - The project must be active and the user must be assigned to it.
    - The phase must belong to the specified project.

    Args:
        team_pk (int):
        enter_hours_calendar (str | Unset):
        body (WorklogInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WorklogInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
        enter_hours_calendar=enter_hours_calendar,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: WorklogInputRequest,
    enter_hours_calendar: str | Unset = UNSET,
) -> Any | WorklogInput | None:
    """Create a worklog

     Log work hours for a team member on a specific project and phase.

    **Required fields:** `orguser`, `project`, `date`, `hours`, `time_type`.

    **Optional fields:** `phase`, `area`, `zone`, `plan`, `annex`, `description`, `is_billable`.

    **Self-entry only:** `orguser` must be **your own** orguser ID (the authenticated user). This
    endpoint does not accept another member's ID. To create or update entries **on behalf of another
    team member** (weekly grid or bulk updates), use `POST /api/v1/timelogs/actions/{org_pk}/` instead.

    **Business rules:**
    - Hours are validated against the user's weekly limit.
    - The project must be active and the user must be assigned to it.
    - The phase must belong to the specified project.

    Args:
        team_pk (int):
        enter_hours_calendar (str | Unset):
        body (WorklogInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WorklogInput
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            body=body,
            enter_hours_calendar=enter_hours_calendar,
        )
    ).parsed
