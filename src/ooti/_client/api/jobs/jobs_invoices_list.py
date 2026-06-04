from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_job_invoice_output_list import PaginatedJobInvoiceOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    job: str | Unset = UNSET,
    contractor: str | Unset = UNSET,
    orguser: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["job"] = job

    params["contractor"] = contractor

    params["orguser"] = orguser

    params["q"] = q

    params["type"] = type_

    params["year"] = year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/jobs/invoices/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedJobInvoiceOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedJobInvoiceOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedJobInvoiceOutputList]:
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
    job: str | Unset = UNSET,
    contractor: str | Unset = UNSET,
    orguser: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedJobInvoiceOutputList]:
    """List subcontractor invoices (AP)

     Return paginated **job invoices** — purchase/AP documents owed to subcontractors and co-contractors
    (distinct from client invoices under `/api/v1/invoices/`).

    Use this endpoint for external AP automation: sync incoming subcontractor bills, monitor validation
    and payment status, and filter by contractor, project, team, or date range.

    **Filters:** `job`, `contractor`, `project`, `type`, `year`, `q`, `is_validated`, date range.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        job (str | Unset):
        contractor (str | Unset):
        orguser (str | Unset):
        q (str | Unset):
        type_ (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedJobInvoiceOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        job=job,
        contractor=contractor,
        orguser=orguser,
        q=q,
        type_=type_,
        year=year,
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
    job: str | Unset = UNSET,
    contractor: str | Unset = UNSET,
    orguser: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedJobInvoiceOutputList | None:
    """List subcontractor invoices (AP)

     Return paginated **job invoices** — purchase/AP documents owed to subcontractors and co-contractors
    (distinct from client invoices under `/api/v1/invoices/`).

    Use this endpoint for external AP automation: sync incoming subcontractor bills, monitor validation
    and payment status, and filter by contractor, project, team, or date range.

    **Filters:** `job`, `contractor`, `project`, `type`, `year`, `q`, `is_validated`, date range.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        job (str | Unset):
        contractor (str | Unset):
        orguser (str | Unset):
        q (str | Unset):
        type_ (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedJobInvoiceOutputList
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        job=job,
        contractor=contractor,
        orguser=orguser,
        q=q,
        type_=type_,
        year=year,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    job: str | Unset = UNSET,
    contractor: str | Unset = UNSET,
    orguser: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Response[Any | PaginatedJobInvoiceOutputList]:
    """List subcontractor invoices (AP)

     Return paginated **job invoices** — purchase/AP documents owed to subcontractors and co-contractors
    (distinct from client invoices under `/api/v1/invoices/`).

    Use this endpoint for external AP automation: sync incoming subcontractor bills, monitor validation
    and payment status, and filter by contractor, project, team, or date range.

    **Filters:** `job`, `contractor`, `project`, `type`, `year`, `q`, `is_validated`, date range.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        job (str | Unset):
        contractor (str | Unset):
        orguser (str | Unset):
        q (str | Unset):
        type_ (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedJobInvoiceOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        job=job,
        contractor=contractor,
        orguser=orguser,
        q=q,
        type_=type_,
        year=year,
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
    job: str | Unset = UNSET,
    contractor: str | Unset = UNSET,
    orguser: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    year: str | Unset = UNSET,
) -> Any | PaginatedJobInvoiceOutputList | None:
    """List subcontractor invoices (AP)

     Return paginated **job invoices** — purchase/AP documents owed to subcontractors and co-contractors
    (distinct from client invoices under `/api/v1/invoices/`).

    Use this endpoint for external AP automation: sync incoming subcontractor bills, monitor validation
    and payment status, and filter by contractor, project, team, or date range.

    **Filters:** `job`, `contractor`, `project`, `type`, `year`, `q`, `is_validated`, date range.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        job (str | Unset):
        contractor (str | Unset):
        orguser (str | Unset):
        q (str | Unset):
        type_ (str | Unset):
        year (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedJobInvoiceOutputList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            job=job,
            contractor=contractor,
            orguser=orguser,
            q=q,
            type_=type_,
            year=year,
        )
    ).parsed
