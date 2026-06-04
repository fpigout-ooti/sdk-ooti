from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organizations_budgets_users_retrieve_response_200 import (
    OrganizationsBudgetsUsersRetrieveResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    filter_orguser: str | Unset = UNSET,
    no_detail: bool | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    week: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["filter_orguser"] = filter_orguser

    params["no_detail"] = no_detail

    params["year"] = year

    params["month"] = month

    params["week"] = week

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/budgets-users/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OrganizationsBudgetsUsersRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = OrganizationsBudgetsUsersRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | OrganizationsBudgetsUsersRetrieveResponse200]:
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
    filter_orguser: str | Unset = UNSET,
    no_detail: bool | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    week: int | Unset = UNSET,
) -> Response[Any | OrganizationsBudgetsUsersRetrieveResponse200]:
    """Get budget data per user

     Return time-budget consumption data for team members.

    Budgets convert financial fees into time budgets (hours) via roles and billable rates. This endpoint
    shows each member's budgeted hours, actual hours logged, and remaining capacity.

    **Filters:** `filter_orguser`, `year`, `month`, `week`, `no_detail` (omit per-project breakdown).

    Args:
        team_pk (int):
        filter_orguser (str | Unset):
        no_detail (bool | Unset):
        year (int | Unset):
        month (int | Unset):
        week (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationsBudgetsUsersRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        filter_orguser=filter_orguser,
        no_detail=no_detail,
        year=year,
        month=month,
        week=week,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    filter_orguser: str | Unset = UNSET,
    no_detail: bool | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    week: int | Unset = UNSET,
) -> Any | OrganizationsBudgetsUsersRetrieveResponse200 | None:
    """Get budget data per user

     Return time-budget consumption data for team members.

    Budgets convert financial fees into time budgets (hours) via roles and billable rates. This endpoint
    shows each member's budgeted hours, actual hours logged, and remaining capacity.

    **Filters:** `filter_orguser`, `year`, `month`, `week`, `no_detail` (omit per-project breakdown).

    Args:
        team_pk (int):
        filter_orguser (str | Unset):
        no_detail (bool | Unset):
        year (int | Unset):
        month (int | Unset):
        week (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationsBudgetsUsersRetrieveResponse200
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        filter_orguser=filter_orguser,
        no_detail=no_detail,
        year=year,
        month=month,
        week=week,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    filter_orguser: str | Unset = UNSET,
    no_detail: bool | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    week: int | Unset = UNSET,
) -> Response[Any | OrganizationsBudgetsUsersRetrieveResponse200]:
    """Get budget data per user

     Return time-budget consumption data for team members.

    Budgets convert financial fees into time budgets (hours) via roles and billable rates. This endpoint
    shows each member's budgeted hours, actual hours logged, and remaining capacity.

    **Filters:** `filter_orguser`, `year`, `month`, `week`, `no_detail` (omit per-project breakdown).

    Args:
        team_pk (int):
        filter_orguser (str | Unset):
        no_detail (bool | Unset):
        year (int | Unset):
        month (int | Unset):
        week (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationsBudgetsUsersRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        filter_orguser=filter_orguser,
        no_detail=no_detail,
        year=year,
        month=month,
        week=week,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    filter_orguser: str | Unset = UNSET,
    no_detail: bool | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    week: int | Unset = UNSET,
) -> Any | OrganizationsBudgetsUsersRetrieveResponse200 | None:
    """Get budget data per user

     Return time-budget consumption data for team members.

    Budgets convert financial fees into time budgets (hours) via roles and billable rates. This endpoint
    shows each member's budgeted hours, actual hours logged, and remaining capacity.

    **Filters:** `filter_orguser`, `year`, `month`, `week`, `no_detail` (omit per-project breakdown).

    Args:
        team_pk (int):
        filter_orguser (str | Unset):
        no_detail (bool | Unset):
        year (int | Unset):
        month (int | Unset):
        week (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationsBudgetsUsersRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            filter_orguser=filter_orguser,
            no_detail=no_detail,
            year=year,
            month=month,
            week=week,
        )
    ).parsed
