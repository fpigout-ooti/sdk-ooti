from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_invoice_item_output_list import PaginatedInvoiceItemOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_pk: int,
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
        "url": "/api/v1/invoices/items/{invoice_pk}/".format(
            invoice_pk=quote(str(invoice_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedInvoiceItemOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedInvoiceItemOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedInvoiceItemOutputList]:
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedInvoiceItemOutputList]:
    """List invoice items

     Return line items for a given invoice.

    Items represent individual billable lines. Depending on the invoice type, items can be phase-based
    (progress invoicing), annex-based, hours-based, expense-based, or generic.

    **Filter:** `invoice` (required query parameter).

    Args:
        invoice_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedInvoiceItemOutputList]
    """

    kwargs = _get_kwargs(
        invoice_pk=invoice_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedInvoiceItemOutputList | None:
    """List invoice items

     Return line items for a given invoice.

    Items represent individual billable lines. Depending on the invoice type, items can be phase-based
    (progress invoicing), annex-based, hours-based, expense-based, or generic.

    **Filter:** `invoice` (required query parameter).

    Args:
        invoice_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedInvoiceItemOutputList
    """

    return sync_detailed(
        invoice_pk=invoice_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedInvoiceItemOutputList]:
    """List invoice items

     Return line items for a given invoice.

    Items represent individual billable lines. Depending on the invoice type, items can be phase-based
    (progress invoicing), annex-based, hours-based, expense-based, or generic.

    **Filter:** `invoice` (required query parameter).

    Args:
        invoice_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedInvoiceItemOutputList]
    """

    kwargs = _get_kwargs(
        invoice_pk=invoice_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedInvoiceItemOutputList | None:
    """List invoice items

     Return line items for a given invoice.

    Items represent individual billable lines. Depending on the invoice type, items can be phase-based
    (progress invoicing), annex-based, hours-based, expense-based, or generic.

    **Filter:** `invoice` (required query parameter).

    Args:
        invoice_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedInvoiceItemOutputList
    """

    return (
        await asyncio_detailed(
            invoice_pk=invoice_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
        )
    ).parsed
