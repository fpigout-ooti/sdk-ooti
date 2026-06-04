from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contractor_input import ContractorInput
from ...models.patched_contractor_input_request import PatchedContractorInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    body: PatchedContractorInputRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/contracts/contractor/{id}/".format(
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
) -> Any | ContractorInput | None:
    if response.status_code == 200:
        response_200 = ContractorInput.from_dict(response.json())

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
) -> Response[Any | ContractorInput]:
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
    body: PatchedContractorInputRequest | Unset = UNSET,
) -> Response[Any | ContractorInput]:
    """Manage contractors (external partners and subcontractors).

    Contractors represent companies or individuals that participate in
    project delivery. They can be co-contractors (invoicing the client
    directly), subcontractors (paid by you), or direct-payment
    subcontractors (pass-through billing).

    Contractors are organization-level entities that can be assigned to
    multiple projects through contracts with fee allocations.

    Args:
        id (int):
        body (PatchedContractorInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContractorInput]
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
    body: PatchedContractorInputRequest | Unset = UNSET,
) -> Any | ContractorInput | None:
    """Manage contractors (external partners and subcontractors).

    Contractors represent companies or individuals that participate in
    project delivery. They can be co-contractors (invoicing the client
    directly), subcontractors (paid by you), or direct-payment
    subcontractors (pass-through billing).

    Contractors are organization-level entities that can be assigned to
    multiple projects through contracts with fee allocations.

    Args:
        id (int):
        body (PatchedContractorInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContractorInput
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
    body: PatchedContractorInputRequest | Unset = UNSET,
) -> Response[Any | ContractorInput]:
    """Manage contractors (external partners and subcontractors).

    Contractors represent companies or individuals that participate in
    project delivery. They can be co-contractors (invoicing the client
    directly), subcontractors (paid by you), or direct-payment
    subcontractors (pass-through billing).

    Contractors are organization-level entities that can be assigned to
    multiple projects through contracts with fee allocations.

    Args:
        id (int):
        body (PatchedContractorInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContractorInput]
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
    body: PatchedContractorInputRequest | Unset = UNSET,
) -> Any | ContractorInput | None:
    """Manage contractors (external partners and subcontractors).

    Contractors represent companies or individuals that participate in
    project delivery. They can be co-contractors (invoicing the client
    directly), subcontractors (paid by you), or direct-payment
    subcontractors (pass-through billing).

    Contractors are organization-level entities that can be assigned to
    multiple projects through contracts with fee allocations.

    Args:
        id (int):
        body (PatchedContractorInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContractorInput
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
