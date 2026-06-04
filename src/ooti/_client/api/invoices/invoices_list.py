import datetime
from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoices_list_order_by_item import InvoicesListOrderByItem
from ...models.paginated_invoice_simple_list import PaginatedInvoiceSimpleList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    amount: float | Unset = UNSET,
    balance: float | Unset = UNSET,
    client_currency: int | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    code: str | Unset = UNSET,
    due_date: datetime.date | Unset = UNSET,
    invoice_date: datetime.date | Unset = UNSET,
    is_closed: bool | Unset = UNSET,
    is_imported: bool | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_scheduled: bool | Unset = UNSET,
    is_sent: bool | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    type_: int | Unset = UNSET,
    order_by: list[InvoicesListOrderByItem] | Unset = UNSET,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["amount"] = amount

    params["balance"] = balance

    params["client_currency"] = client_currency

    json_client_query: list[int] | Unset = UNSET
    if not isinstance(client_query, Unset):
        json_client_query = client_query

    params["client"] = json_client_query

    params["code"] = code

    json_due_date: str | Unset = UNSET
    if not isinstance(due_date, Unset):
        json_due_date = due_date.isoformat()
    params["due_date"] = json_due_date

    json_invoice_date: str | Unset = UNSET
    if not isinstance(invoice_date, Unset):
        json_invoice_date = invoice_date.isoformat()
    params["invoice_date"] = json_invoice_date

    params["is_closed"] = is_closed

    params["is_imported"] = is_imported

    params["is_paid"] = is_paid

    params["is_scheduled"] = is_scheduled

    params["is_sent"] = is_sent

    params["is_valid"] = is_valid

    params["type"] = type_

    json_order_by: list[str] | Unset = UNSET
    if not isinstance(order_by, Unset):
        json_order_by = []
        for order_by_item_data in order_by:
            order_by_item = order_by_item_data.value
            json_order_by.append(order_by_item)

    params["order_by"] = json_order_by

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["team"] = team

    params["project"] = project

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["status"] = status

    params["month"] = month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/invoices/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedInvoiceSimpleList | None:
    if response.status_code == 200:
        response_200 = PaginatedInvoiceSimpleList.from_dict(response.json())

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
) -> Response[Any | PaginatedInvoiceSimpleList]:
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
    amount: float | Unset = UNSET,
    balance: float | Unset = UNSET,
    client_currency: int | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    code: str | Unset = UNSET,
    due_date: datetime.date | Unset = UNSET,
    invoice_date: datetime.date | Unset = UNSET,
    is_closed: bool | Unset = UNSET,
    is_imported: bool | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_scheduled: bool | Unset = UNSET,
    is_sent: bool | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    type_: int | Unset = UNSET,
    order_by: list[InvoicesListOrderByItem] | Unset = UNSET,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Response[Any | PaginatedInvoiceSimpleList]:
    """List invoices

     Return invoices for the organization, optionally filtered.

    **Filters:** `team`, `project`, `client`, `start_date`/`end_date` (by invoice date), `status`,
    `is_paid`, `is_sent`, `is_valid`, `is_closed`, `code`, `type`, `payment_type`, `balance`,
    `client_currency`, `is_imported`, `is_scheduled`.

    **Sorting:** Use `order_by` with fields like `code`, `type`, `invoice_date`, `due_date`, `balance`,
    `amount`, `status`.

    **Pagination:** Default page size is 100.

    **Business rules:**
    - Closed invoices (`is_closed=true`) are excluded by default unless explicitly filtered.
    - Only invoices the user has permission to view are returned.

    Args:
        org_pk (int):
        amount (float | Unset):
        balance (float | Unset):
        client_currency (int | Unset):
        client_query (list[int] | Unset):
        code (str | Unset):
        due_date (datetime.date | Unset):
        invoice_date (datetime.date | Unset):
        is_closed (bool | Unset):
        is_imported (bool | Unset):
        is_paid (bool | Unset):
        is_scheduled (bool | Unset):
        is_sent (bool | Unset):
        is_valid (bool | Unset):
        type_ (int | Unset):
        order_by (list[InvoicesListOrderByItem] | Unset):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedInvoiceSimpleList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        amount=amount,
        balance=balance,
        client_currency=client_currency,
        client_query=client_query,
        code=code,
        due_date=due_date,
        invoice_date=invoice_date,
        is_closed=is_closed,
        is_imported=is_imported,
        is_paid=is_paid,
        is_scheduled=is_scheduled,
        is_sent=is_sent,
        is_valid=is_valid,
        type_=type_,
        order_by=order_by,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        start_date=start_date,
        end_date=end_date,
        status=status,
        month=month,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    amount: float | Unset = UNSET,
    balance: float | Unset = UNSET,
    client_currency: int | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    code: str | Unset = UNSET,
    due_date: datetime.date | Unset = UNSET,
    invoice_date: datetime.date | Unset = UNSET,
    is_closed: bool | Unset = UNSET,
    is_imported: bool | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_scheduled: bool | Unset = UNSET,
    is_sent: bool | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    type_: int | Unset = UNSET,
    order_by: list[InvoicesListOrderByItem] | Unset = UNSET,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Any | PaginatedInvoiceSimpleList | None:
    """List invoices

     Return invoices for the organization, optionally filtered.

    **Filters:** `team`, `project`, `client`, `start_date`/`end_date` (by invoice date), `status`,
    `is_paid`, `is_sent`, `is_valid`, `is_closed`, `code`, `type`, `payment_type`, `balance`,
    `client_currency`, `is_imported`, `is_scheduled`.

    **Sorting:** Use `order_by` with fields like `code`, `type`, `invoice_date`, `due_date`, `balance`,
    `amount`, `status`.

    **Pagination:** Default page size is 100.

    **Business rules:**
    - Closed invoices (`is_closed=true`) are excluded by default unless explicitly filtered.
    - Only invoices the user has permission to view are returned.

    Args:
        org_pk (int):
        amount (float | Unset):
        balance (float | Unset):
        client_currency (int | Unset):
        client_query (list[int] | Unset):
        code (str | Unset):
        due_date (datetime.date | Unset):
        invoice_date (datetime.date | Unset):
        is_closed (bool | Unset):
        is_imported (bool | Unset):
        is_paid (bool | Unset):
        is_scheduled (bool | Unset):
        is_sent (bool | Unset):
        is_valid (bool | Unset):
        type_ (int | Unset):
        order_by (list[InvoicesListOrderByItem] | Unset):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedInvoiceSimpleList
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        amount=amount,
        balance=balance,
        client_currency=client_currency,
        client_query=client_query,
        code=code,
        due_date=due_date,
        invoice_date=invoice_date,
        is_closed=is_closed,
        is_imported=is_imported,
        is_paid=is_paid,
        is_scheduled=is_scheduled,
        is_sent=is_sent,
        is_valid=is_valid,
        type_=type_,
        order_by=order_by,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        start_date=start_date,
        end_date=end_date,
        status=status,
        month=month,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    amount: float | Unset = UNSET,
    balance: float | Unset = UNSET,
    client_currency: int | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    code: str | Unset = UNSET,
    due_date: datetime.date | Unset = UNSET,
    invoice_date: datetime.date | Unset = UNSET,
    is_closed: bool | Unset = UNSET,
    is_imported: bool | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_scheduled: bool | Unset = UNSET,
    is_sent: bool | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    type_: int | Unset = UNSET,
    order_by: list[InvoicesListOrderByItem] | Unset = UNSET,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Response[Any | PaginatedInvoiceSimpleList]:
    """List invoices

     Return invoices for the organization, optionally filtered.

    **Filters:** `team`, `project`, `client`, `start_date`/`end_date` (by invoice date), `status`,
    `is_paid`, `is_sent`, `is_valid`, `is_closed`, `code`, `type`, `payment_type`, `balance`,
    `client_currency`, `is_imported`, `is_scheduled`.

    **Sorting:** Use `order_by` with fields like `code`, `type`, `invoice_date`, `due_date`, `balance`,
    `amount`, `status`.

    **Pagination:** Default page size is 100.

    **Business rules:**
    - Closed invoices (`is_closed=true`) are excluded by default unless explicitly filtered.
    - Only invoices the user has permission to view are returned.

    Args:
        org_pk (int):
        amount (float | Unset):
        balance (float | Unset):
        client_currency (int | Unset):
        client_query (list[int] | Unset):
        code (str | Unset):
        due_date (datetime.date | Unset):
        invoice_date (datetime.date | Unset):
        is_closed (bool | Unset):
        is_imported (bool | Unset):
        is_paid (bool | Unset):
        is_scheduled (bool | Unset):
        is_sent (bool | Unset):
        is_valid (bool | Unset):
        type_ (int | Unset):
        order_by (list[InvoicesListOrderByItem] | Unset):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedInvoiceSimpleList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        amount=amount,
        balance=balance,
        client_currency=client_currency,
        client_query=client_query,
        code=code,
        due_date=due_date,
        invoice_date=invoice_date,
        is_closed=is_closed,
        is_imported=is_imported,
        is_paid=is_paid,
        is_scheduled=is_scheduled,
        is_sent=is_sent,
        is_valid=is_valid,
        type_=type_,
        order_by=order_by,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        start_date=start_date,
        end_date=end_date,
        status=status,
        month=month,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    amount: float | Unset = UNSET,
    balance: float | Unset = UNSET,
    client_currency: int | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    code: str | Unset = UNSET,
    due_date: datetime.date | Unset = UNSET,
    invoice_date: datetime.date | Unset = UNSET,
    is_closed: bool | Unset = UNSET,
    is_imported: bool | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_scheduled: bool | Unset = UNSET,
    is_sent: bool | Unset = UNSET,
    is_valid: bool | Unset = UNSET,
    type_: int | Unset = UNSET,
    order_by: list[InvoicesListOrderByItem] | Unset = UNSET,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    month: str | Unset = UNSET,
) -> Any | PaginatedInvoiceSimpleList | None:
    """List invoices

     Return invoices for the organization, optionally filtered.

    **Filters:** `team`, `project`, `client`, `start_date`/`end_date` (by invoice date), `status`,
    `is_paid`, `is_sent`, `is_valid`, `is_closed`, `code`, `type`, `payment_type`, `balance`,
    `client_currency`, `is_imported`, `is_scheduled`.

    **Sorting:** Use `order_by` with fields like `code`, `type`, `invoice_date`, `due_date`, `balance`,
    `amount`, `status`.

    **Pagination:** Default page size is 100.

    **Business rules:**
    - Closed invoices (`is_closed=true`) are excluded by default unless explicitly filtered.
    - Only invoices the user has permission to view are returned.

    Args:
        org_pk (int):
        amount (float | Unset):
        balance (float | Unset):
        client_currency (int | Unset):
        client_query (list[int] | Unset):
        code (str | Unset):
        due_date (datetime.date | Unset):
        invoice_date (datetime.date | Unset):
        is_closed (bool | Unset):
        is_imported (bool | Unset):
        is_paid (bool | Unset):
        is_scheduled (bool | Unset):
        is_sent (bool | Unset):
        is_valid (bool | Unset):
        type_ (int | Unset):
        order_by (list[InvoicesListOrderByItem] | Unset):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        month (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedInvoiceSimpleList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            amount=amount,
            balance=balance,
            client_currency=client_currency,
            client_query=client_query,
            code=code,
            due_date=due_date,
            invoice_date=invoice_date,
            is_closed=is_closed,
            is_imported=is_imported,
            is_paid=is_paid,
            is_scheduled=is_scheduled,
            is_sent=is_sent,
            is_valid=is_valid,
            type_=type_,
            order_by=order_by,
            ordering=ordering,
            page=page,
            page_size=page_size,
            team=team,
            project=project,
            start_date=start_date,
            end_date=end_date,
            status=status,
            month=month,
        )
    ).parsed
