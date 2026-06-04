from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_fee_project_list import PaginatedFeeProjectList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/fees/projects/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedFeeProjectList | None:
    if response.status_code == 200:
        response_200 = PaginatedFeeProjectList.from_dict(response.json())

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
) -> Response[Any | PaginatedFeeProjectList]:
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
) -> Response[Any | PaginatedFeeProjectList]:
    """List fee structures

     Return fee structures (fee projects) for the organization or a specific project.

    A fee structure groups phases and their associated fee allocations. A project may have multiple fee
    structures (e.g., for different contract lots or amendments).

    **Pagination:** Default page size is 50.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedFeeProjectList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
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
) -> Any | PaginatedFeeProjectList | None:
    """List fee structures

     Return fee structures (fee projects) for the organization or a specific project.

    A fee structure groups phases and their associated fee allocations. A project may have multiple fee
    structures (e.g., for different contract lots or amendments).

    **Pagination:** Default page size is 50.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedFeeProjectList
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedFeeProjectList]:
    """List fee structures

     Return fee structures (fee projects) for the organization or a specific project.

    A fee structure groups phases and their associated fee allocations. A project may have multiple fee
    structures (e.g., for different contract lots or amendments).

    **Pagination:** Default page size is 50.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedFeeProjectList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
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
) -> Any | PaginatedFeeProjectList | None:
    """List fee structures

     Return fee structures (fee projects) for the organization or a specific project.

    A fee structure groups phases and their associated fee allocations. A project may have multiple fee
    structures (e.g., for different contract lots or amendments).

    **Pagination:** Default page size is 50.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedFeeProjectList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
        )
    ).parsed
