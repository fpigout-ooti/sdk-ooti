from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expenses_pdf_count_retrieve_response_200 import ExpensesPdfCountRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    old_count: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["old_count"] = old_count

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/expenses/pdf_count/{id}/".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ExpensesPdfCountRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = ExpensesPdfCountRetrieveResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ExpensesPdfCountRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    old_count: str | Unset = UNSET,
) -> Response[Any | ExpensesPdfCountRetrieveResponse200]:
    """Get expense report PDF count

     Return the number of PDF versions generated for an expense report.

    Optionally pass `old_count` to compare against the current count and determine whether a new version
    is ready.

    Args:
        id (int):
        old_count (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpensesPdfCountRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        old_count=old_count,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    old_count: str | Unset = UNSET,
) -> Any | ExpensesPdfCountRetrieveResponse200 | None:
    """Get expense report PDF count

     Return the number of PDF versions generated for an expense report.

    Optionally pass `old_count` to compare against the current count and determine whether a new version
    is ready.

    Args:
        id (int):
        old_count (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpensesPdfCountRetrieveResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        old_count=old_count,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    old_count: str | Unset = UNSET,
) -> Response[Any | ExpensesPdfCountRetrieveResponse200]:
    """Get expense report PDF count

     Return the number of PDF versions generated for an expense report.

    Optionally pass `old_count` to compare against the current count and determine whether a new version
    is ready.

    Args:
        id (int):
        old_count (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpensesPdfCountRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        old_count=old_count,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    old_count: str | Unset = UNSET,
) -> Any | ExpensesPdfCountRetrieveResponse200 | None:
    """Get expense report PDF count

     Return the number of PDF versions generated for an expense report.

    Optionally pass `old_count` to compare against the current count and determine whether a new version
    is ready.

    Args:
        id (int):
        old_count (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpensesPdfCountRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            old_count=old_count,
        )
    ).parsed
