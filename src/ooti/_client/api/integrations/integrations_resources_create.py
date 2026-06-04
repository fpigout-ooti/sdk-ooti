from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_resources_create_body import IntegrationsResourcesCreateBody
from ...models.integrations_resources_create_response_200 import (
    IntegrationsResourcesCreateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    resource: str,
    *,
    body: IntegrationsResourcesCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/resources/{resource}/".format(
            resource=quote(str(resource), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | IntegrationsResourcesCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsResourcesCreateResponse200.from_dict(response.json())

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
) -> Response[Any | IntegrationsResourcesCreateResponse200]:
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
    body: IntegrationsResourcesCreateBody | Unset = UNSET,
) -> Response[Any | IntegrationsResourcesCreateResponse200]:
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
        body (IntegrationsResourcesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesCreateResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesCreateBody | Unset = UNSET,
) -> Any | IntegrationsResourcesCreateResponse200 | None:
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
        body (IntegrationsResourcesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesCreateResponse200
    """

    return sync_detailed(
        resource=resource,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesCreateBody | Unset = UNSET,
) -> Response[Any | IntegrationsResourcesCreateResponse200]:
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
        body (IntegrationsResourcesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsResourcesCreateResponse200]
    """

    kwargs = _get_kwargs(
        resource=resource,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource: str,
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsResourcesCreateBody | Unset = UNSET,
) -> Any | IntegrationsResourcesCreateResponse200 | None:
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
        body (IntegrationsResourcesCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsResourcesCreateResponse200
    """

    return (
        await asyncio_detailed(
            resource=resource,
            client=client,
            body=body,
        )
    ).parsed
