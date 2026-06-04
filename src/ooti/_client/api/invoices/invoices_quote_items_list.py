from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_item import QuoteItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    quote_pk: int,
    *,
    ordering: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/invoices/quote_items/{quote_pk}/".format(
            quote_pk=quote(str(quote_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[QuoteItem] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = QuoteItem.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[QuoteItem]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Response[Any | list[QuoteItem]]:
    """List quote items

     Return line items for a given quote.

    Quote items represent individual fee lines within a quote, typically generated from the project's
    phases and annexes.

    Args:
        quote_pk (int):
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[QuoteItem]]
    """

    kwargs = _get_kwargs(
        quote_pk=quote_pk,
        ordering=ordering,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Any | list[QuoteItem] | None:
    """List quote items

     Return line items for a given quote.

    Quote items represent individual fee lines within a quote, typically generated from the project's
    phases and annexes.

    Args:
        quote_pk (int):
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[QuoteItem]
    """

    return sync_detailed(
        quote_pk=quote_pk,
        client=client,
        ordering=ordering,
    ).parsed


async def asyncio_detailed(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Response[Any | list[QuoteItem]]:
    """List quote items

     Return line items for a given quote.

    Quote items represent individual fee lines within a quote, typically generated from the project's
    phases and annexes.

    Args:
        quote_pk (int):
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[QuoteItem]]
    """

    kwargs = _get_kwargs(
        quote_pk=quote_pk,
        ordering=ordering,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Any | list[QuoteItem] | None:
    """List quote items

     Return line items for a given quote.

    Quote items represent individual fee lines within a quote, typically generated from the project's
    phases and annexes.

    Args:
        quote_pk (int):
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[QuoteItem]
    """

    return (
        await asyncio_detailed(
            quote_pk=quote_pk,
            client=client,
            ordering=ordering,
        )
    ).parsed
