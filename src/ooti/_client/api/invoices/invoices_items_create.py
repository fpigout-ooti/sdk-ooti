from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoice_item_input import InvoiceItemInput
from ...models.invoice_item_input_request import InvoiceItemInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_pk: int,
    *,
    body: InvoiceItemInputRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/invoices/items/{invoice_pk}/".format(
            invoice_pk=quote(str(invoice_pk), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InvoiceItemInput | None:
    if response.status_code == 201:
        response_201 = InvoiceItemInput.from_dict(response.json())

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
) -> Response[Any | InvoiceItemInput]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceItemInputRequest | Unset = UNSET,
) -> Response[Any | InvoiceItemInput]:
    """Create an invoice item

     Add a line item to an invoice.

    The item is automatically linked to the invoice's tax codes. The invoice must be updatable (not sent
    or validated). Credit note items cannot be added to validated credit notes.

    Args:
        invoice_pk (int):
        body (InvoiceItemInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoiceItemInput]
    """

    kwargs = _get_kwargs(
        invoice_pk=invoice_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceItemInputRequest | Unset = UNSET,
) -> Any | InvoiceItemInput | None:
    """Create an invoice item

     Add a line item to an invoice.

    The item is automatically linked to the invoice's tax codes. The invoice must be updatable (not sent
    or validated). Credit note items cannot be added to validated credit notes.

    Args:
        invoice_pk (int):
        body (InvoiceItemInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoiceItemInput
    """

    return sync_detailed(
        invoice_pk=invoice_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceItemInputRequest | Unset = UNSET,
) -> Response[Any | InvoiceItemInput]:
    """Create an invoice item

     Add a line item to an invoice.

    The item is automatically linked to the invoice's tax codes. The invoice must be updatable (not sent
    or validated). Credit note items cannot be added to validated credit notes.

    Args:
        invoice_pk (int):
        body (InvoiceItemInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoiceItemInput]
    """

    kwargs = _get_kwargs(
        invoice_pk=invoice_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceItemInputRequest | Unset = UNSET,
) -> Any | InvoiceItemInput | None:
    """Create an invoice item

     Add a line item to an invoice.

    The item is automatically linked to the invoice's tax codes. The invoice must be updatable (not sent
    or validated). Credit note items cannot be added to validated credit notes.

    Args:
        invoice_pk (int):
        body (InvoiceItemInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoiceItemInput
    """

    return (
        await asyncio_detailed(
            invoice_pk=invoice_pk,
            client=client,
            body=body,
        )
    ).parsed
