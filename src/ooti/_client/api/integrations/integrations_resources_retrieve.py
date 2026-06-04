from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_resources_retrieve_response_200 import (
    IntegrationsResourcesRetrieveResponse200,
)
from ...types import Response


def _get_kwargs(
    resource: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/resources/{resource}/".format(
            resource=quote(str(resource), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | IntegrationsResourcesRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsResourcesRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | IntegrationsResourcesRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsResourcesRetrieveResponse200]:
    """List or create resources

     Generic resource endpoint for integration platforms.

    **GET** — List resources of the specified type.
    **POST** — Create a new resource.

    Available resources: `projects`, `tasks`, `zones`, `invoices`, `clients`, `contacts`, `expenses`,
    `worklogs`.

    Access is controlled by the API token's scopes (e.g., `read:projects`, `write:invoices`).

    **Request body:** Fields depend on the resource type. Refer to the corresponding resource endpoint
    for field documentation.

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsResourcesRetrieveResponse200 | None:
    """List or create resources

     Generic resource endpoint for integration platforms.

    **GET** — List resources of the specified type.
    **POST** — Create a new resource.

    Available resources: `projects`, `tasks`, `zones`, `invoices`, `clients`, `contacts`, `expenses`,
    `worklogs`.

    Access is controlled by the API token's scopes (e.g., `read:projects`, `write:invoices`).

    **Request body:** Fields depend on the resource type. Refer to the corresponding resource endpoint
    for field documentation.

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesRetrieveResponse200
    """

    return sync_detailed(
        resource=resource,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsResourcesRetrieveResponse200]:
    """List or create resources

     Generic resource endpoint for integration platforms.

    **GET** — List resources of the specified type.
    **POST** — Create a new resource.

    Available resources: `projects`, `tasks`, `zones`, `invoices`, `clients`, `contacts`, `expenses`,
    `worklogs`.

    Access is controlled by the API token's scopes (e.g., `read:projects`, `write:invoices`).

    **Request body:** Fields depend on the resource type. Refer to the corresponding resource endpoint
    for field documentation.

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsResourcesRetrieveResponse200 | None:
    """List or create resources

     Generic resource endpoint for integration platforms.

    **GET** — List resources of the specified type.
    **POST** — Create a new resource.

    Available resources: `projects`, `tasks`, `zones`, `invoices`, `clients`, `contacts`, `expenses`,
    `worklogs`.

    Access is controlled by the API token's scopes (e.g., `read:projects`, `write:invoices`).

    **Request body:** Fields depend on the resource type. Refer to the corresponding resource endpoint
    for field documentation.

    Args:
        resource (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            resource=resource,
            client=client,
        )
    ).parsed
