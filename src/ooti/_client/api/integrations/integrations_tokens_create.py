from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_token_create import ApiTokenCreate
from ...models.api_token_create_request import ApiTokenCreateRequest
from ...types import Response


def _get_kwargs(
    *,
    body: ApiTokenCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/tokens/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiTokenCreate | None:
    if response.status_code == 201:
        response_201 = ApiTokenCreate.from_dict(response.json())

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
) -> Response[Any | ApiTokenCreate]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ApiTokenCreateRequest,
) -> Response[Any | ApiTokenCreate]:
    """Create an API token

     Create a new API token with specified permission scopes.

    **Primary path:** Call this endpoint with an org-admin JWT (from `POST /api/v1/token-auth/`). The
    web-app Integrations settings page can also create tokens on some plans but may be unavailable —
    prefer this API for automation and all plan tiers.

    **Next steps:** Test with `GET /api/v1/integrations/whoami/` using `X-API-Token: <token>`, then
    subscribe via `POST /api/v1/integrations/webhook/subscribe/`.

    **Important:** The token value is only returned in the creation response. Store it securely — it
    cannot be retrieved later.

    Scopes follow the `action:resource` format (e.g., `['read:projects', 'write:invoices']`.Use the
    `available-scopes` action to discover valid scopes.

    Args:
        body (ApiTokenCreateRequest): Serializer for creating new API tokens

            Returns the token value once upon creation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiTokenCreate]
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
    body: ApiTokenCreateRequest,
) -> Any | ApiTokenCreate | None:
    """Create an API token

     Create a new API token with specified permission scopes.

    **Primary path:** Call this endpoint with an org-admin JWT (from `POST /api/v1/token-auth/`). The
    web-app Integrations settings page can also create tokens on some plans but may be unavailable —
    prefer this API for automation and all plan tiers.

    **Next steps:** Test with `GET /api/v1/integrations/whoami/` using `X-API-Token: <token>`, then
    subscribe via `POST /api/v1/integrations/webhook/subscribe/`.

    **Important:** The token value is only returned in the creation response. Store it securely — it
    cannot be retrieved later.

    Scopes follow the `action:resource` format (e.g., `['read:projects', 'write:invoices']`.Use the
    `available-scopes` action to discover valid scopes.

    Args:
        body (ApiTokenCreateRequest): Serializer for creating new API tokens

            Returns the token value once upon creation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiTokenCreate
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ApiTokenCreateRequest,
) -> Response[Any | ApiTokenCreate]:
    """Create an API token

     Create a new API token with specified permission scopes.

    **Primary path:** Call this endpoint with an org-admin JWT (from `POST /api/v1/token-auth/`). The
    web-app Integrations settings page can also create tokens on some plans but may be unavailable —
    prefer this API for automation and all plan tiers.

    **Next steps:** Test with `GET /api/v1/integrations/whoami/` using `X-API-Token: <token>`, then
    subscribe via `POST /api/v1/integrations/webhook/subscribe/`.

    **Important:** The token value is only returned in the creation response. Store it securely — it
    cannot be retrieved later.

    Scopes follow the `action:resource` format (e.g., `['read:projects', 'write:invoices']`.Use the
    `available-scopes` action to discover valid scopes.

    Args:
        body (ApiTokenCreateRequest): Serializer for creating new API tokens

            Returns the token value once upon creation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiTokenCreate]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ApiTokenCreateRequest,
) -> Any | ApiTokenCreate | None:
    """Create an API token

     Create a new API token with specified permission scopes.

    **Primary path:** Call this endpoint with an org-admin JWT (from `POST /api/v1/token-auth/`). The
    web-app Integrations settings page can also create tokens on some plans but may be unavailable —
    prefer this API for automation and all plan tiers.

    **Next steps:** Test with `GET /api/v1/integrations/whoami/` using `X-API-Token: <token>`, then
    subscribe via `POST /api/v1/integrations/webhook/subscribe/`.

    **Important:** The token value is only returned in the creation response. Store it securely — it
    cannot be retrieved later.

    Scopes follow the `action:resource` format (e.g., `['read:projects', 'write:invoices']`.Use the
    `available-scopes` action to discover valid scopes.

    Args:
        body (ApiTokenCreateRequest): Serializer for creating new API tokens

            Returns the token value once upon creation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiTokenCreate
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
