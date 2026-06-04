from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_time_off_request_list import PaginatedTimeOffRequestList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    month: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_recuperation: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["inbox_type"] = inbox_type

    params["month"] = month

    params["created_by"] = created_by

    params["is_validated"] = is_validated

    params["is_recuperation"] = is_recuperation

    params["is_reviewed"] = is_reviewed

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["year"] = year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/timelogs/timeoff-requests/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedTimeOffRequestList | None:
    if response.status_code == 200:
        response_200 = PaginatedTimeOffRequestList.from_dict(response.json())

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
) -> Response[Any | PaginatedTimeOffRequestList]:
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
    inbox_type: str | Unset = UNSET,
    month: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_recuperation: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedTimeOffRequestList]:
    r"""List time-off requests

     Return time-off requests for the organization, filtered by team, member, status, date range, and
    more.

    **Filters:** `orguser`, `team`, `is_validated`, `is_refused`, `is_cancelled`, `is_draft`,
    `inbox_type` (all/validatees), `start_date`/`end_date`, `sort_by`.

    **Pagination:** Default page size is 50.

    Results are scoped to requests the caller has permission to view, based on their validation and
    management permissions.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        inbox_type (str | Unset):
        month (str | Unset):
        created_by (str | Unset):
        is_validated (str | Unset):
        is_recuperation (str | Unset):
        is_reviewed (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedTimeOffRequestList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        inbox_type=inbox_type,
        month=month,
        created_by=created_by,
        is_validated=is_validated,
        is_recuperation=is_recuperation,
        is_reviewed=is_reviewed,
        start_date=start_date,
        end_date=end_date,
        year=year,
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
    inbox_type: str | Unset = UNSET,
    month: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_recuperation: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedTimeOffRequestList | None:
    r"""List time-off requests

     Return time-off requests for the organization, filtered by team, member, status, date range, and
    more.

    **Filters:** `orguser`, `team`, `is_validated`, `is_refused`, `is_cancelled`, `is_draft`,
    `inbox_type` (all/validatees), `start_date`/`end_date`, `sort_by`.

    **Pagination:** Default page size is 50.

    Results are scoped to requests the caller has permission to view, based on their validation and
    management permissions.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        inbox_type (str | Unset):
        month (str | Unset):
        created_by (str | Unset):
        is_validated (str | Unset):
        is_recuperation (str | Unset):
        is_reviewed (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedTimeOffRequestList
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        inbox_type=inbox_type,
        month=month,
        created_by=created_by,
        is_validated=is_validated,
        is_recuperation=is_recuperation,
        is_reviewed=is_reviewed,
        start_date=start_date,
        end_date=end_date,
        year=year,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    month: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_recuperation: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedTimeOffRequestList]:
    r"""List time-off requests

     Return time-off requests for the organization, filtered by team, member, status, date range, and
    more.

    **Filters:** `orguser`, `team`, `is_validated`, `is_refused`, `is_cancelled`, `is_draft`,
    `inbox_type` (all/validatees), `start_date`/`end_date`, `sort_by`.

    **Pagination:** Default page size is 50.

    Results are scoped to requests the caller has permission to view, based on their validation and
    management permissions.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        inbox_type (str | Unset):
        month (str | Unset):
        created_by (str | Unset):
        is_validated (str | Unset):
        is_recuperation (str | Unset):
        is_reviewed (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedTimeOffRequestList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        inbox_type=inbox_type,
        month=month,
        created_by=created_by,
        is_validated=is_validated,
        is_recuperation=is_recuperation,
        is_reviewed=is_reviewed,
        start_date=start_date,
        end_date=end_date,
        year=year,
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
    inbox_type: str | Unset = UNSET,
    month: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    is_validated: str | Unset = UNSET,
    is_recuperation: str | Unset = UNSET,
    is_reviewed: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedTimeOffRequestList | None:
    r"""List time-off requests

     Return time-off requests for the organization, filtered by team, member, status, date range, and
    more.

    **Filters:** `orguser`, `team`, `is_validated`, `is_refused`, `is_cancelled`, `is_draft`,
    `inbox_type` (all/validatees), `start_date`/`end_date`, `sort_by`.

    **Pagination:** Default page size is 50.

    Results are scoped to requests the caller has permission to view, based on their validation and
    management permissions.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        inbox_type (str | Unset):
        month (str | Unset):
        created_by (str | Unset):
        is_validated (str | Unset):
        is_recuperation (str | Unset):
        is_reviewed (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedTimeOffRequestList
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            inbox_type=inbox_type,
            month=month,
            created_by=created_by,
            is_validated=is_validated,
            is_recuperation=is_recuperation,
            is_reviewed=is_reviewed,
            start_date=start_date,
            end_date=end_date,
            year=year,
        )
    ).parsed
