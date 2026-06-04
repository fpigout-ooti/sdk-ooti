from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_fixed_cost_month_output_list import PaginatedFixedCostMonthOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    fixed_cost: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["fixed_cost"] = fixed_cost

    params["year"] = year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/costs/month/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedFixedCostMonthOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedFixedCostMonthOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedFixedCostMonthOutputList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    fixed_cost: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedFixedCostMonthOutputList]:
    """List fixed cost months

     Return monthly budgeted and actual amounts for fixed costs.

    Each row represents one calendar month for a given fixed cost line. Amounts can be provided HT
    (`amount_budgeted`, `amount_actual`) or TTC (`amount_budgeted_ttc`, `amount_actual_ttc`).

    **Filters:** `fixed_cost`, `year`.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        fixed_cost (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedFixedCostMonthOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        fixed_cost=fixed_cost,
        year=year,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    fixed_cost: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedFixedCostMonthOutputList | None:
    """List fixed cost months

     Return monthly budgeted and actual amounts for fixed costs.

    Each row represents one calendar month for a given fixed cost line. Amounts can be provided HT
    (`amount_budgeted`, `amount_actual`) or TTC (`amount_budgeted_ttc`, `amount_actual_ttc`).

    **Filters:** `fixed_cost`, `year`.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        fixed_cost (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedFixedCostMonthOutputList
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        fixed_cost=fixed_cost,
        year=year,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    fixed_cost: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedFixedCostMonthOutputList]:
    """List fixed cost months

     Return monthly budgeted and actual amounts for fixed costs.

    Each row represents one calendar month for a given fixed cost line. Amounts can be provided HT
    (`amount_budgeted`, `amount_actual`) or TTC (`amount_budgeted_ttc`, `amount_actual_ttc`).

    **Filters:** `fixed_cost`, `year`.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        fixed_cost (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedFixedCostMonthOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        fixed_cost=fixed_cost,
        year=year,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    fixed_cost: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedFixedCostMonthOutputList | None:
    """List fixed cost months

     Return monthly budgeted and actual amounts for fixed costs.

    Each row represents one calendar month for a given fixed cost line. Amounts can be provided HT
    (`amount_budgeted`, `amount_actual`) or TTC (`amount_budgeted_ttc`, `amount_actual_ttc`).

    **Filters:** `fixed_cost`, `year`.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        fixed_cost (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedFixedCostMonthOutputList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            fixed_cost=fixed_cost,
            year=year,
        )
    ).parsed
