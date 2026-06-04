from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_whoami_retrieve_response_200 import (
    IntegrationsWhoamiRetrieveResponse200,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/whoami/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | IntegrationsWhoamiRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsWhoamiRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | IntegrationsWhoamiRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsWhoamiRetrieveResponse200]:
    """Verify API token authentication

     Verify that the provided API token is valid and return the associated user and organization
    information.

    **Authentication:** `X-API-Token: <token>` only (not JWT). Create tokens via `POST
    /api/v1/integrations/tokens/` using an admin JWT from `POST /api/v1/token-auth/`.

    Integration platforms (Make.com, Zapier, n8n) call this while setting up a connection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWhoamiRetrieveResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsWhoamiRetrieveResponse200 | None:
    """Verify API token authentication

     Verify that the provided API token is valid and return the associated user and organization
    information.

    **Authentication:** `X-API-Token: <token>` only (not JWT). Create tokens via `POST
    /api/v1/integrations/tokens/` using an admin JWT from `POST /api/v1/token-auth/`.

    Integration platforms (Make.com, Zapier, n8n) call this while setting up a connection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWhoamiRetrieveResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsWhoamiRetrieveResponse200]:
    """Verify API token authentication

     Verify that the provided API token is valid and return the associated user and organization
    information.

    **Authentication:** `X-API-Token: <token>` only (not JWT). Create tokens via `POST
    /api/v1/integrations/tokens/` using an admin JWT from `POST /api/v1/token-auth/`.

    Integration platforms (Make.com, Zapier, n8n) call this while setting up a connection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWhoamiRetrieveResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsWhoamiRetrieveResponse200 | None:
    """Verify API token authentication

     Verify that the provided API token is valid and return the associated user and organization
    information.

    **Authentication:** `X-API-Token: <token>` only (not JWT). Create tokens via `POST
    /api/v1/integrations/tokens/` using an admin JWT from `POST /api/v1/token-auth/`.

    Integration platforms (Make.com, Zapier, n8n) call this while setting up a connection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWhoamiRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
