from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.costs_copy_fee_allocations_from_subcontractor_fees_create_body import (
    CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody,
)
from ...models.costs_copy_fee_allocations_from_subcontractor_fees_create_response_200 import (
    CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_pk: int,
    *,
    body: CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset = UNSET,
    annexes: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["annexes"] = annexes

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/costs/copy-fee-allocations-from-subcontractor-fees/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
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
) -> Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200.from_dict(
            response.json()
        )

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
) -> Response[Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset = UNSET,
    annexes: str | Unset = UNSET,
) -> Response[Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200]:
    """Copy from subcontractor fees (like copy from estimates)

    Args:
        project_pk (int):
        annexes (str | Unset):
        body (CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
        annexes=annexes,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset = UNSET,
    annexes: str | Unset = UNSET,
) -> Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200 | None:
    """Copy from subcontractor fees (like copy from estimates)

    Args:
        project_pk (int):
        annexes (str | Unset):
        body (CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        body=body,
        annexes=annexes,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset = UNSET,
    annexes: str | Unset = UNSET,
) -> Response[Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200]:
    """Copy from subcontractor fees (like copy from estimates)

    Args:
        project_pk (int):
        annexes (str | Unset):
        body (CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
        annexes=annexes,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset = UNSET,
    annexes: str | Unset = UNSET,
) -> Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200 | None:
    """Copy from subcontractor fees (like copy from estimates)

    Args:
        project_pk (int):
        annexes (str | Unset):
        body (CostsCopyFeeAllocationsFromSubcontractorFeesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCopyFeeAllocationsFromSubcontractorFeesCreateResponse200
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            body=body,
            annexes=annexes,
        )
    ).parsed
