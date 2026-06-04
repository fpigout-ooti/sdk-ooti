from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_resources_partial_update_body import (
    IntegrationsResourcesPartialUpdateBody,
)
from ...models.integrations_resources_partial_update_response_200 import (
    IntegrationsResourcesPartialUpdateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    resource: str,
    id: int,
    *,
    body: IntegrationsResourcesPartialUpdateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/integrations/resources/{resource}/{id}/".format(
            resource=quote(str(resource), safe=""),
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
) -> Any | IntegrationsResourcesPartialUpdateResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsResourcesPartialUpdateResponse200.from_dict(response.json())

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
) -> Response[Any | IntegrationsResourcesPartialUpdateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    resource: str,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesPartialUpdateBody | Unset = UNSET,
) -> Response[Any | IntegrationsResourcesPartialUpdateResponse200]:
    """Get, update, or delete a resource

     Generic resource detail endpoint for integration platforms.

    **GET** — Retrieve a resource by ID.
    **PATCH** — Partially update a resource.
    **DELETE** — Delete a resource.

    Access is controlled by the API token's scopes.

    Args:
        resource (str):
        id (int):
        body (IntegrationsResourcesPartialUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesPartialUpdateResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource: str,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesPartialUpdateBody | Unset = UNSET,
) -> Any | IntegrationsResourcesPartialUpdateResponse200 | None:
    """Get, update, or delete a resource

     Generic resource detail endpoint for integration platforms.

    **GET** — Retrieve a resource by ID.
    **PATCH** — Partially update a resource.
    **DELETE** — Delete a resource.

    Access is controlled by the API token's scopes.

    Args:
        resource (str):
        id (int):
        body (IntegrationsResourcesPartialUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesPartialUpdateResponse200
    """

    return sync_detailed(
        resource=resource,
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    resource: str,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesPartialUpdateBody | Unset = UNSET,
) -> Response[Any | IntegrationsResourcesPartialUpdateResponse200]:
    """Get, update, or delete a resource

     Generic resource detail endpoint for integration platforms.

    **GET** — Retrieve a resource by ID.
    **PATCH** — Partially update a resource.
    **DELETE** — Delete a resource.

    Access is controlled by the API token's scopes.

    Args:
        resource (str):
        id (int):
        body (IntegrationsResourcesPartialUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesPartialUpdateResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource: str,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesPartialUpdateBody | Unset = UNSET,
) -> Any | IntegrationsResourcesPartialUpdateResponse200 | None:
    """Get, update, or delete a resource

     Generic resource detail endpoint for integration platforms.

    **GET** — Retrieve a resource by ID.
    **PATCH** — Partially update a resource.
    **DELETE** — Delete a resource.

    Access is controlled by the API token's scopes.

    Args:
        resource (str):
        id (int):
        body (IntegrationsResourcesPartialUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesPartialUpdateResponse200
    """

    return (
        await asyncio_detailed(
            resource=resource,
            id=id,
            client=client,
            body=body,
        )
    ).parsed
