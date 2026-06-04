from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoices_partial_update_response_200 import InvoicesPartialUpdateResponse200
from ...models.patched_invoice_update_request import PatchedInvoiceUpdateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    body: PatchedInvoiceUpdateRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/invoices/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InvoicesPartialUpdateResponse200 | None:
    if response.status_code == 200:
        response_200 = InvoicesPartialUpdateResponse200.from_dict(response.json())

        return response_200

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
) -> Response[Any | InvoicesPartialUpdateResponse200]:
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
    body: PatchedInvoiceUpdateRequest | Unset = UNSET,
) -> Response[Any | InvoicesPartialUpdateResponse200]:
    """Partially update an invoice

     Update selected invoice fields such as dates, client, and status flags. This endpoint drives all
    state transitions in the invoice lifecycle.

    **State transitions via status flags:**

    | Transition | Field to set | Effect |
    |------------|-------------|--------|
    | Draft → Validated | `is_valid: true` | Locks amounts, triggers PDF, updates `phase.amount_billed`
    cache |
    | Validated → Sent | `is_sent: true` | Invoice appears in sent filters |
    | Sent → Paid | `is_paid: true` + `payment_date` | Counted in finance reports and FEC export |

    **Validation pre-conditions (checked when setting `is_valid=true`):**
    - At least one item has `amount > 0` — otherwise `items_have_amounts` check fails
    - No item exceeds its billable amount (`amount ≤ total_fees − past_billed_amount`) — **over-
    invoicing guard**
    - Tax codes configured if tax is applicable
    - Invoice date falls within an open accounting period

    **Side-effects of setting `is_valid=true`:**
    - `phase.amount_billed` cache is updated — the invoice immediately counts in `already_billed` and
    realized revenue from this point, not from `is_sent` or `is_paid`
    - PDF generation becomes available (async via Celery, not synchronous)
    - **Irreversible**: once validated, amounts are locked. To correct, create a credit note (`type=9`).

    **Editing restrictions after validation:**
    - Most amount fields become read-only once `is_valid=true`
    - Dates must still fall within open accounting periods

    Args:
        id (int):
        body (PatchedInvoiceUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoicesPartialUpdateResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedInvoiceUpdateRequest | Unset = UNSET,
) -> Any | InvoicesPartialUpdateResponse200 | None:
    """Partially update an invoice

     Update selected invoice fields such as dates, client, and status flags. This endpoint drives all
    state transitions in the invoice lifecycle.

    **State transitions via status flags:**

    | Transition | Field to set | Effect |
    |------------|-------------|--------|
    | Draft → Validated | `is_valid: true` | Locks amounts, triggers PDF, updates `phase.amount_billed`
    cache |
    | Validated → Sent | `is_sent: true` | Invoice appears in sent filters |
    | Sent → Paid | `is_paid: true` + `payment_date` | Counted in finance reports and FEC export |

    **Validation pre-conditions (checked when setting `is_valid=true`):**
    - At least one item has `amount > 0` — otherwise `items_have_amounts` check fails
    - No item exceeds its billable amount (`amount ≤ total_fees − past_billed_amount`) — **over-
    invoicing guard**
    - Tax codes configured if tax is applicable
    - Invoice date falls within an open accounting period

    **Side-effects of setting `is_valid=true`:**
    - `phase.amount_billed` cache is updated — the invoice immediately counts in `already_billed` and
    realized revenue from this point, not from `is_sent` or `is_paid`
    - PDF generation becomes available (async via Celery, not synchronous)
    - **Irreversible**: once validated, amounts are locked. To correct, create a credit note (`type=9`).

    **Editing restrictions after validation:**
    - Most amount fields become read-only once `is_valid=true`
    - Dates must still fall within open accounting periods

    Args:
        id (int):
        body (PatchedInvoiceUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoicesPartialUpdateResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedInvoiceUpdateRequest | Unset = UNSET,
) -> Response[Any | InvoicesPartialUpdateResponse200]:
    """Partially update an invoice

     Update selected invoice fields such as dates, client, and status flags. This endpoint drives all
    state transitions in the invoice lifecycle.

    **State transitions via status flags:**

    | Transition | Field to set | Effect |
    |------------|-------------|--------|
    | Draft → Validated | `is_valid: true` | Locks amounts, triggers PDF, updates `phase.amount_billed`
    cache |
    | Validated → Sent | `is_sent: true` | Invoice appears in sent filters |
    | Sent → Paid | `is_paid: true` + `payment_date` | Counted in finance reports and FEC export |

    **Validation pre-conditions (checked when setting `is_valid=true`):**
    - At least one item has `amount > 0` — otherwise `items_have_amounts` check fails
    - No item exceeds its billable amount (`amount ≤ total_fees − past_billed_amount`) — **over-
    invoicing guard**
    - Tax codes configured if tax is applicable
    - Invoice date falls within an open accounting period

    **Side-effects of setting `is_valid=true`:**
    - `phase.amount_billed` cache is updated — the invoice immediately counts in `already_billed` and
    realized revenue from this point, not from `is_sent` or `is_paid`
    - PDF generation becomes available (async via Celery, not synchronous)
    - **Irreversible**: once validated, amounts are locked. To correct, create a credit note (`type=9`).

    **Editing restrictions after validation:**
    - Most amount fields become read-only once `is_valid=true`
    - Dates must still fall within open accounting periods

    Args:
        id (int):
        body (PatchedInvoiceUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoicesPartialUpdateResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedInvoiceUpdateRequest | Unset = UNSET,
) -> Any | InvoicesPartialUpdateResponse200 | None:
    """Partially update an invoice

     Update selected invoice fields such as dates, client, and status flags. This endpoint drives all
    state transitions in the invoice lifecycle.

    **State transitions via status flags:**

    | Transition | Field to set | Effect |
    |------------|-------------|--------|
    | Draft → Validated | `is_valid: true` | Locks amounts, triggers PDF, updates `phase.amount_billed`
    cache |
    | Validated → Sent | `is_sent: true` | Invoice appears in sent filters |
    | Sent → Paid | `is_paid: true` + `payment_date` | Counted in finance reports and FEC export |

    **Validation pre-conditions (checked when setting `is_valid=true`):**
    - At least one item has `amount > 0` — otherwise `items_have_amounts` check fails
    - No item exceeds its billable amount (`amount ≤ total_fees − past_billed_amount`) — **over-
    invoicing guard**
    - Tax codes configured if tax is applicable
    - Invoice date falls within an open accounting period

    **Side-effects of setting `is_valid=true`:**
    - `phase.amount_billed` cache is updated — the invoice immediately counts in `already_billed` and
    realized revenue from this point, not from `is_sent` or `is_paid`
    - PDF generation becomes available (async via Celery, not synchronous)
    - **Irreversible**: once validated, amounts are locked. To correct, create a credit note (`type=9`).

    **Editing restrictions after validation:**
    - Most amount fields become read-only once `is_valid=true`
    - Dates must still fall within open accounting periods

    Args:
        id (int):
        body (PatchedInvoiceUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoicesPartialUpdateResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
