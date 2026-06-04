from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.jobs_invoices_items_generate_create_body import JobsInvoicesItemsGenerateCreateBody
from ...models.jobs_invoices_items_generate_create_response_200 import (
    JobsInvoicesItemsGenerateCreateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    body: JobsInvoicesItemsGenerateCreateBody | Unset = UNSET,
    invoice: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["invoice"] = invoice

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/jobs/invoices/items/generate/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | JobsInvoicesItemsGenerateCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = JobsInvoicesItemsGenerateCreateResponse200.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | JobsInvoicesItemsGenerateCreateResponse200]:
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
    body: JobsInvoicesItemsGenerateCreateBody | Unset = UNSET,
    invoice: str | Unset = UNSET,
) -> Response[Any | JobsInvoicesItemsGenerateCreateResponse200]:
    """Generate subcontractor invoice line items

     Auto-generate line items on a job invoice from the contractor's linked jobs and contract data. Pass
    `invoice` (job invoice PK) in the query string or request body.

    Use after creating a subcontractor invoice shell to populate billable lines before AP validation.

    Args:
        org_pk (int):
        invoice (str | Unset):
        body (JobsInvoicesItemsGenerateCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JobsInvoicesItemsGenerateCreateResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
        invoice=invoice,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: JobsInvoicesItemsGenerateCreateBody | Unset = UNSET,
    invoice: str | Unset = UNSET,
) -> Any | JobsInvoicesItemsGenerateCreateResponse200 | None:
    """Generate subcontractor invoice line items

     Auto-generate line items on a job invoice from the contractor's linked jobs and contract data. Pass
    `invoice` (job invoice PK) in the query string or request body.

    Use after creating a subcontractor invoice shell to populate billable lines before AP validation.

    Args:
        org_pk (int):
        invoice (str | Unset):
        body (JobsInvoicesItemsGenerateCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JobsInvoicesItemsGenerateCreateResponse200
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        body=body,
        invoice=invoice,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: JobsInvoicesItemsGenerateCreateBody | Unset = UNSET,
    invoice: str | Unset = UNSET,
) -> Response[Any | JobsInvoicesItemsGenerateCreateResponse200]:
    """Generate subcontractor invoice line items

     Auto-generate line items on a job invoice from the contractor's linked jobs and contract data. Pass
    `invoice` (job invoice PK) in the query string or request body.

    Use after creating a subcontractor invoice shell to populate billable lines before AP validation.

    Args:
        org_pk (int):
        invoice (str | Unset):
        body (JobsInvoicesItemsGenerateCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JobsInvoicesItemsGenerateCreateResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
        invoice=invoice,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: JobsInvoicesItemsGenerateCreateBody | Unset = UNSET,
    invoice: str | Unset = UNSET,
) -> Any | JobsInvoicesItemsGenerateCreateResponse200 | None:
    """Generate subcontractor invoice line items

     Auto-generate line items on a job invoice from the contractor's linked jobs and contract data. Pass
    `invoice` (job invoice PK) in the query string or request body.

    Use after creating a subcontractor invoice shell to populate billable lines before AP validation.

    Args:
        org_pk (int):
        invoice (str | Unset):
        body (JobsInvoicesItemsGenerateCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JobsInvoicesItemsGenerateCreateResponse200
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
            invoice=invoice,
        )
    ).parsed
