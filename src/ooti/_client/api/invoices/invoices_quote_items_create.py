from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_item_input import QuoteItemInput
from ...models.quote_item_input_request import QuoteItemInputRequest
from ...types import Response


def _get_kwargs(
    quote_pk: int,
    *,
    body: QuoteItemInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/invoices/quote_items/{quote_pk}/".format(
            quote_pk=quote(str(quote_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | QuoteItemInput | None:
    if response.status_code == 201:
        response_201 = QuoteItemInput.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | QuoteItemInput]:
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
    body: QuoteItemInputRequest,
) -> Response[Any | QuoteItemInput]:
    """Create a quote item

     Add a line item to a quote.

    Items cannot be added to approved or rejected quotes.

    Args:
        quote_pk (int):
        body (QuoteItemInputRequest): Write serializer for QuoteItem.

            Resolves deliverable content types via Django's ContentType framework
            instead of importing cross-app model classes directly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | QuoteItemInput]
    """

    kwargs = _get_kwargs(
        quote_pk=quote_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    body: QuoteItemInputRequest,
) -> Any | QuoteItemInput | None:
    """Create a quote item

     Add a line item to a quote.

    Items cannot be added to approved or rejected quotes.

    Args:
        quote_pk (int):
        body (QuoteItemInputRequest): Write serializer for QuoteItem.

            Resolves deliverable content types via Django's ContentType framework
            instead of importing cross-app model classes directly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | QuoteItemInput
    """

    return sync_detailed(
        quote_pk=quote_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    body: QuoteItemInputRequest,
) -> Response[Any | QuoteItemInput]:
    """Create a quote item

     Add a line item to a quote.

    Items cannot be added to approved or rejected quotes.

    Args:
        quote_pk (int):
        body (QuoteItemInputRequest): Write serializer for QuoteItem.

            Resolves deliverable content types via Django's ContentType framework
            instead of importing cross-app model classes directly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | QuoteItemInput]
    """

    kwargs = _get_kwargs(
        quote_pk=quote_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    quote_pk: int,
    *,
    client: AuthenticatedClient,
    body: QuoteItemInputRequest,
) -> Any | QuoteItemInput | None:
    """Create a quote item

     Add a line item to a quote.

    Items cannot be added to approved or rejected quotes.

    Args:
        quote_pk (int):
        body (QuoteItemInputRequest): Write serializer for QuoteItem.

            Resolves deliverable content types via Django's ContentType framework
            instead of importing cross-app model classes directly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | QuoteItemInput
    """

    return (
        await asyncio_detailed(
            quote_pk=quote_pk,
            client=client,
            body=body,
        )
    ).parsed
