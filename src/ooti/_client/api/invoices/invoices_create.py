from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoice_create import InvoiceCreate
from ...models.invoice_create_request import InvoiceCreateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    body: InvoiceCreateRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/invoices/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InvoiceCreate | None:
    if response.status_code == 201:
        response_201 = InvoiceCreate.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | InvoiceCreate]:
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
    body: InvoiceCreateRequest | Unset = UNSET,
) -> Response[Any | InvoiceCreate]:
    """Create an invoice

     Create a new invoice for a project.

    **`type` values (integer, required):**

    | Value | Meaning |
    |-------|---------|
    | `1` | Production — standard fee invoice linked to project phases |
    | `3` | FFNE — end-of-contract fees (Frais de Fin de mission) |
    | `5` | Advance — deposit / down-payment before work starts |
    | `9` | Credit Note — cancels or partially reverses a validated invoice |

    **Key fields:** `project`, `client`, `invoice_date`, `type`, `team`. Items (phase items, annex
    items) are managed separately after invoice creation via the items endpoints.

    **Item model depends on `departments_enabled`:**
    - `departments_enabled=false` (default): auto-creates one `PhaseItem` per phase and one `AnnexItem`
    per annex.
    - `departments_enabled=true`: auto-creates one `ContractInvoiceItem` per contract item instead.

    **Business rules:**
    - The invoice date must fall within an open accounting period.
    - A project must have at least one client to create an invoice.
    - Credit notes (`type=9`) require a reference to the original invoice.

    Args:
        org_pk (int):
        body (InvoiceCreateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoiceCreate]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceCreateRequest | Unset = UNSET,
) -> Any | InvoiceCreate | None:
    """Create an invoice

     Create a new invoice for a project.

    **`type` values (integer, required):**

    | Value | Meaning |
    |-------|---------|
    | `1` | Production — standard fee invoice linked to project phases |
    | `3` | FFNE — end-of-contract fees (Frais de Fin de mission) |
    | `5` | Advance — deposit / down-payment before work starts |
    | `9` | Credit Note — cancels or partially reverses a validated invoice |

    **Key fields:** `project`, `client`, `invoice_date`, `type`, `team`. Items (phase items, annex
    items) are managed separately after invoice creation via the items endpoints.

    **Item model depends on `departments_enabled`:**
    - `departments_enabled=false` (default): auto-creates one `PhaseItem` per phase and one `AnnexItem`
    per annex.
    - `departments_enabled=true`: auto-creates one `ContractInvoiceItem` per contract item instead.

    **Business rules:**
    - The invoice date must fall within an open accounting period.
    - A project must have at least one client to create an invoice.
    - Credit notes (`type=9`) require a reference to the original invoice.

    Args:
        org_pk (int):
        body (InvoiceCreateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoiceCreate
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceCreateRequest | Unset = UNSET,
) -> Response[Any | InvoiceCreate]:
    """Create an invoice

     Create a new invoice for a project.

    **`type` values (integer, required):**

    | Value | Meaning |
    |-------|---------|
    | `1` | Production — standard fee invoice linked to project phases |
    | `3` | FFNE — end-of-contract fees (Frais de Fin de mission) |
    | `5` | Advance — deposit / down-payment before work starts |
    | `9` | Credit Note — cancels or partially reverses a validated invoice |

    **Key fields:** `project`, `client`, `invoice_date`, `type`, `team`. Items (phase items, annex
    items) are managed separately after invoice creation via the items endpoints.

    **Item model depends on `departments_enabled`:**
    - `departments_enabled=false` (default): auto-creates one `PhaseItem` per phase and one `AnnexItem`
    per annex.
    - `departments_enabled=true`: auto-creates one `ContractInvoiceItem` per contract item instead.

    **Business rules:**
    - The invoice date must fall within an open accounting period.
    - A project must have at least one client to create an invoice.
    - Credit notes (`type=9`) require a reference to the original invoice.

    Args:
        org_pk (int):
        body (InvoiceCreateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvoiceCreate]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: InvoiceCreateRequest | Unset = UNSET,
) -> Any | InvoiceCreate | None:
    """Create an invoice

     Create a new invoice for a project.

    **`type` values (integer, required):**

    | Value | Meaning |
    |-------|---------|
    | `1` | Production — standard fee invoice linked to project phases |
    | `3` | FFNE — end-of-contract fees (Frais de Fin de mission) |
    | `5` | Advance — deposit / down-payment before work starts |
    | `9` | Credit Note — cancels or partially reverses a validated invoice |

    **Key fields:** `project`, `client`, `invoice_date`, `type`, `team`. Items (phase items, annex
    items) are managed separately after invoice creation via the items endpoints.

    **Item model depends on `departments_enabled`:**
    - `departments_enabled=false` (default): auto-creates one `PhaseItem` per phase and one `AnnexItem`
    per annex.
    - `departments_enabled=true`: auto-creates one `ContractInvoiceItem` per contract item instead.

    **Business rules:**
    - The invoice date must fall within an open accounting period.
    - A project must have at least one client to create an invoice.
    - Credit notes (`type=9`) require a reference to the original invoice.

    Args:
        org_pk (int):
        body (InvoiceCreateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvoiceCreate
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
        )
    ).parsed
