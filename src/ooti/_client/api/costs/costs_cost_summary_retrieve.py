from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.costs_cost_summary_retrieve_response_200 import CostsCostSummaryRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    year: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["year"] = year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/costs/cost-summary/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CostsCostSummaryRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = CostsCostSummaryRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | CostsCostSummaryRetrieveResponse200]:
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
    year: str | Unset = UNSET,
) -> Response[Any | CostsCostSummaryRetrieveResponse200]:
    """Get fixed cost summary

     Return aggregated budgeted and actual fixed costs for a team and year, optionally filtered by
    department. Requires `manage_costs` or `manage_payroll` on the team.

    Args:
        team_pk (int):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCostSummaryRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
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
    year: str | Unset = UNSET,
) -> Any | CostsCostSummaryRetrieveResponse200 | None:
    """Get fixed cost summary

     Return aggregated budgeted and actual fixed costs for a team and year, optionally filtered by
    department. Requires `manage_costs` or `manage_payroll` on the team.

    Args:
        team_pk (int):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCostSummaryRetrieveResponse200
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        year=year,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    year: str | Unset = UNSET,
) -> Response[Any | CostsCostSummaryRetrieveResponse200]:
    """Get fixed cost summary

     Return aggregated budgeted and actual fixed costs for a team and year, optionally filtered by
    department. Requires `manage_costs` or `manage_payroll` on the team.

    Args:
        team_pk (int):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCostSummaryRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        year=year,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    year: str | Unset = UNSET,
) -> Any | CostsCostSummaryRetrieveResponse200 | None:
    """Get fixed cost summary

     Return aggregated budgeted and actual fixed costs for a team and year, optionally filtered by
    department. Requires `manage_costs` or `manage_payroll` on the team.

    Args:
        team_pk (int):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCostSummaryRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            year=year,
        )
    ).parsed
