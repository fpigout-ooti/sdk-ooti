from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.costs_cost_composition_charts_retrieve_response_200 import (
    CostsCostCompositionChartsRetrieveResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    year: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["year"] = year

    params["month"] = month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/costs/cost-composition-charts/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CostsCostCompositionChartsRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = CostsCostCompositionChartsRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | CostsCostCompositionChartsRetrieveResponse200]:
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
    month: str | Unset = UNSET,
) -> Response[Any | CostsCostCompositionChartsRetrieveResponse200]:
    """Get cost composition charts

     Retrieve cost composition chart data broken down by category for a given team, year, and optional
    month.

    Args:
        team_pk (int):
        year (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCostCompositionChartsRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        year=year,
        month=month,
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
    month: str | Unset = UNSET,
) -> Any | CostsCostCompositionChartsRetrieveResponse200 | None:
    """Get cost composition charts

     Retrieve cost composition chart data broken down by category for a given team, year, and optional
    month.

    Args:
        team_pk (int):
        year (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCostCompositionChartsRetrieveResponse200
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        year=year,
        month=month,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    year: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Response[Any | CostsCostCompositionChartsRetrieveResponse200]:
    """Get cost composition charts

     Retrieve cost composition chart data broken down by category for a given team, year, and optional
    month.

    Args:
        team_pk (int):
        year (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCostCompositionChartsRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        year=year,
        month=month,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    year: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Any | CostsCostCompositionChartsRetrieveResponse200 | None:
    """Get cost composition charts

     Retrieve cost composition chart data broken down by category for a given team, year, and optional
    month.

    Args:
        team_pk (int):
        year (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCostCompositionChartsRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            year=year,
            month=month,
        )
    ).parsed
