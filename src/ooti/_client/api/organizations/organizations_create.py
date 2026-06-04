from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organization_input import OrganizationInput
from ...models.organization_input_request import OrganizationInputRequest
from ...types import Response


def _get_kwargs(
    *,
    body: OrganizationInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/list/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OrganizationInput | None:
    if response.status_code == 201:
        response_201 = OrganizationInput.from_dict(response.json())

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
) -> Response[Any | OrganizationInput]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: OrganizationInputRequest,
) -> Response[Any | OrganizationInput]:
    """Create a new organization

     Create an organization (tenant). Each organization represents an independent entity with its own
    projects, members, invoices, and settings.

    The authenticated user becomes the owner of the newly created organization. A user may only create
    one organization unless explicitly permitted.

    Args:
        body (OrganizationInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationInput]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: OrganizationInputRequest,
) -> Any | OrganizationInput | None:
    """Create a new organization

     Create an organization (tenant). Each organization represents an independent entity with its own
    projects, members, invoices, and settings.

    The authenticated user becomes the owner of the newly created organization. A user may only create
    one organization unless explicitly permitted.

    Args:
        body (OrganizationInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationInput
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: OrganizationInputRequest,
) -> Response[Any | OrganizationInput]:
    """Create a new organization

     Create an organization (tenant). Each organization represents an independent entity with its own
    projects, members, invoices, and settings.

    The authenticated user becomes the owner of the newly created organization. A user may only create
    one organization unless explicitly permitted.

    Args:
        body (OrganizationInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationInput]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: OrganizationInputRequest,
) -> Any | OrganizationInput | None:
    """Create a new organization

     Create an organization (tenant). Each organization represents an independent entity with its own
    projects, members, invoices, and settings.

    The authenticated user becomes the owner of the newly created organization. A user may only create
    one organization unless explicitly permitted.

    Args:
        body (OrganizationInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationInput
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
