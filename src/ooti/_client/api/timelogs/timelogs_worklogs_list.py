from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_worklog_member_list import PaginatedWorklogMemberList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    all_teams: str | Unset = UNSET,
    week: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    is_draft: str | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    day: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["all_teams"] = all_teams

    params["week"] = week

    params["is_validated"] = is_validated

    params["is_reviewed"] = is_reviewed

    params["is_draft"] = is_draft

    params["inbox_type"] = inbox_type

    json_day: list[str] | Unset = UNSET
    if not isinstance(day, Unset):
        json_day = day

    params["day"] = json_day

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/timelogs/worklogs/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedWorklogMemberList | None:
    if response.status_code == 200:
        response_200 = PaginatedWorklogMemberList.from_dict(response.json())

        return response_200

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
) -> Response[Any | PaginatedWorklogMemberList]:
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    all_teams: str | Unset = UNSET,
    week: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    is_draft: str | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    day: list[str] | Unset = UNSET,
) -> Response[Any | PaginatedWorklogMemberList]:
    """List worklogs

     Return work time entries for the organization, filtered by team, project, phase, date range, and
    more.

    **Filters:** `orguser`, `project`, `phase`, `project_team`, `area`, `zone`, `plan`, `annex`, `week`,
    `day` (multi-value), `date`, `start_date`/`end_date`, `is_billable`, `is_draft`, `is_reviewed`,
    `all_teams`, `time_type`, `group_by`.

    **Pagination:** Default page size is 50.

    The level of detail returned (cost data, billing data) depends on the caller's permissions.

    **Self-entry vs proxy entry:** Each row belongs to an `orguser`. When creating via this endpoint,
    `orguser` must be **your own** orguser ID (the authenticated user) — do not pass another member's ID
    here. To log on behalf of someone else, use `POST /api/v1/timelogs/actions/{org_pk}/` (requires
    `manage_worklogs` or a validator relationship).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        all_teams (str | Unset):
        week (str | Unset):
        is_validated (str | Unset):
        is_reviewed (str | Unset):
        is_draft (str | Unset):
        inbox_type (str | Unset):
        day (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedWorklogMemberList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        all_teams=all_teams,
        week=week,
        is_validated=is_validated,
        is_reviewed=is_reviewed,
        is_draft=is_draft,
        inbox_type=inbox_type,
        day=day,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    all_teams: str | Unset = UNSET,
    week: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    is_draft: str | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    day: list[str] | Unset = UNSET,
) -> Any | PaginatedWorklogMemberList | None:
    """List worklogs

     Return work time entries for the organization, filtered by team, project, phase, date range, and
    more.

    **Filters:** `orguser`, `project`, `phase`, `project_team`, `area`, `zone`, `plan`, `annex`, `week`,
    `day` (multi-value), `date`, `start_date`/`end_date`, `is_billable`, `is_draft`, `is_reviewed`,
    `all_teams`, `time_type`, `group_by`.

    **Pagination:** Default page size is 50.

    The level of detail returned (cost data, billing data) depends on the caller's permissions.

    **Self-entry vs proxy entry:** Each row belongs to an `orguser`. When creating via this endpoint,
    `orguser` must be **your own** orguser ID (the authenticated user) — do not pass another member's ID
    here. To log on behalf of someone else, use `POST /api/v1/timelogs/actions/{org_pk}/` (requires
    `manage_worklogs` or a validator relationship).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        all_teams (str | Unset):
        week (str | Unset):
        is_validated (str | Unset):
        is_reviewed (str | Unset):
        is_draft (str | Unset):
        inbox_type (str | Unset):
        day (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedWorklogMemberList
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        all_teams=all_teams,
        week=week,
        is_validated=is_validated,
        is_reviewed=is_reviewed,
        is_draft=is_draft,
        inbox_type=inbox_type,
        day=day,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    all_teams: str | Unset = UNSET,
    week: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    is_draft: str | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    day: list[str] | Unset = UNSET,
) -> Response[Any | PaginatedWorklogMemberList]:
    """List worklogs

     Return work time entries for the organization, filtered by team, project, phase, date range, and
    more.

    **Filters:** `orguser`, `project`, `phase`, `project_team`, `area`, `zone`, `plan`, `annex`, `week`,
    `day` (multi-value), `date`, `start_date`/`end_date`, `is_billable`, `is_draft`, `is_reviewed`,
    `all_teams`, `time_type`, `group_by`.

    **Pagination:** Default page size is 50.

    The level of detail returned (cost data, billing data) depends on the caller's permissions.

    **Self-entry vs proxy entry:** Each row belongs to an `orguser`. When creating via this endpoint,
    `orguser` must be **your own** orguser ID (the authenticated user) — do not pass another member's ID
    here. To log on behalf of someone else, use `POST /api/v1/timelogs/actions/{org_pk}/` (requires
    `manage_worklogs` or a validator relationship).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        all_teams (str | Unset):
        week (str | Unset):
        is_validated (str | Unset):
        is_reviewed (str | Unset):
        is_draft (str | Unset):
        inbox_type (str | Unset):
        day (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedWorklogMemberList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        all_teams=all_teams,
        week=week,
        is_validated=is_validated,
        is_reviewed=is_reviewed,
        is_draft=is_draft,
        inbox_type=inbox_type,
        day=day,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    all_teams: str | Unset = UNSET,
    week: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    is_draft: str | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    day: list[str] | Unset = UNSET,
) -> Any | PaginatedWorklogMemberList | None:
    """List worklogs

     Return work time entries for the organization, filtered by team, project, phase, date range, and
    more.

    **Filters:** `orguser`, `project`, `phase`, `project_team`, `area`, `zone`, `plan`, `annex`, `week`,
    `day` (multi-value), `date`, `start_date`/`end_date`, `is_billable`, `is_draft`, `is_reviewed`,
    `all_teams`, `time_type`, `group_by`.

    **Pagination:** Default page size is 50.

    The level of detail returned (cost data, billing data) depends on the caller's permissions.

    **Self-entry vs proxy entry:** Each row belongs to an `orguser`. When creating via this endpoint,
    `orguser` must be **your own** orguser ID (the authenticated user) — do not pass another member's ID
    here. To log on behalf of someone else, use `POST /api/v1/timelogs/actions/{org_pk}/` (requires
    `manage_worklogs` or a validator relationship).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        all_teams (str | Unset):
        week (str | Unset):
        is_validated (str | Unset):
        is_reviewed (str | Unset):
        is_draft (str | Unset):
        inbox_type (str | Unset):
        day (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedWorklogMemberList
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            all_teams=all_teams,
            week=week,
            is_validated=is_validated,
            is_reviewed=is_reviewed,
            is_draft=is_draft,
            inbox_type=inbox_type,
            day=day,
        )
    ).parsed
