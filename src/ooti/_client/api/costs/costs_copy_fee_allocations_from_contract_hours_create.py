from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.costs_copy_fee_allocations_from_contract_hours_create_body import (
    CostsCopyFeeAllocationsFromContractHoursCreateBody,
)
from ...models.costs_copy_fee_allocations_from_contract_hours_create_response_200 import (
    CostsCopyFeeAllocationsFromContractHoursCreateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_pk: int,
    *,
    body: CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/costs/copy-fee-allocations-from-contract-hours/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = CostsCopyFeeAllocationsFromContractHoursCreateResponse200.from_dict(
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
) -> Response[Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200]:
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
    body: CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset = UNSET,
) -> Response[Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200]:
    """Copy fee allocations from contract hours

     Generate fee allocation entries based on contract hour distributions for a project. Optionally
    restrict to annexes only.

    Args:
        project_pk (int):
        body (CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset = UNSET,
) -> Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200 | None:
    """Copy fee allocations from contract hours

     Generate fee allocation entries based on contract hour distributions for a project. Optionally
    restrict to annexes only.

    Args:
        project_pk (int):
        body (CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset = UNSET,
) -> Response[Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200]:
    """Copy fee allocations from contract hours

     Generate fee allocation entries based on contract hour distributions for a project. Optionally
    restrict to annexes only.

    Args:
        project_pk (int):
        body (CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset = UNSET,
) -> Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200 | None:
    """Copy fee allocations from contract hours

     Generate fee allocation entries based on contract hour distributions for a project. Optionally
    restrict to annexes only.

    Args:
        project_pk (int):
        body (CostsCopyFeeAllocationsFromContractHoursCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CostsCopyFeeAllocationsFromContractHoursCreateResponse200
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            body=body,
        )
    ).parsed
