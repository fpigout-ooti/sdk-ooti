from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.token_obtain_pair import TokenObtainPair
from ...models.token_obtain_pair_request import TokenObtainPairRequest
from ...types import Response


def _get_kwargs(
    *,
    body: TokenObtainPairRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/token-auth/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TokenObtainPair | None:
    if response.status_code == 200:
        response_200 = TokenObtainPair.from_dict(response.json())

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
) -> Response[Any | TokenObtainPair]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenObtainPairRequest,
) -> Response[Any | TokenObtainPair]:
    """Obtain access token

     Exchange user credentials for a JWT access token and a refresh token.

    The **access token** must be included in subsequent API requests via the `Authorization: JWT
    <access-token>` header.

    The **refresh token** can be used at `/api/v1/token-refresh/` to obtain a new access token when the
    current one expires.

    **Integrations (Make, Zapier, n8n):** JWT is for interactive apps and for creating API tokens as an
    org admin via `POST /api/v1/integrations/tokens/`. Integration endpoints then use `X-API-Token` (see
    `GET /api/v1/integrations/whoami/`).

    An optional `locale` field may be provided to set the language context for the response.

    Args:
        body (TokenObtainPairRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TokenObtainPair]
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
    client: AuthenticatedClient | Client,
    body: TokenObtainPairRequest,
) -> Any | TokenObtainPair | None:
    """Obtain access token

     Exchange user credentials for a JWT access token and a refresh token.

    The **access token** must be included in subsequent API requests via the `Authorization: JWT
    <access-token>` header.

    The **refresh token** can be used at `/api/v1/token-refresh/` to obtain a new access token when the
    current one expires.

    **Integrations (Make, Zapier, n8n):** JWT is for interactive apps and for creating API tokens as an
    org admin via `POST /api/v1/integrations/tokens/`. Integration endpoints then use `X-API-Token` (see
    `GET /api/v1/integrations/whoami/`).

    An optional `locale` field may be provided to set the language context for the response.

    Args:
        body (TokenObtainPairRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TokenObtainPair
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenObtainPairRequest,
) -> Response[Any | TokenObtainPair]:
    """Obtain access token

     Exchange user credentials for a JWT access token and a refresh token.

    The **access token** must be included in subsequent API requests via the `Authorization: JWT
    <access-token>` header.

    The **refresh token** can be used at `/api/v1/token-refresh/` to obtain a new access token when the
    current one expires.

    **Integrations (Make, Zapier, n8n):** JWT is for interactive apps and for creating API tokens as an
    org admin via `POST /api/v1/integrations/tokens/`. Integration endpoints then use `X-API-Token` (see
    `GET /api/v1/integrations/whoami/`).

    An optional `locale` field may be provided to set the language context for the response.

    Args:
        body (TokenObtainPairRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TokenObtainPair]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TokenObtainPairRequest,
) -> Any | TokenObtainPair | None:
    """Obtain access token

     Exchange user credentials for a JWT access token and a refresh token.

    The **access token** must be included in subsequent API requests via the `Authorization: JWT
    <access-token>` header.

    The **refresh token** can be used at `/api/v1/token-refresh/` to obtain a new access token when the
    current one expires.

    **Integrations (Make, Zapier, n8n):** JWT is for interactive apps and for creating API tokens as an
    org admin via `POST /api/v1/integrations/tokens/`. Integration endpoints then use `X-API-Token` (see
    `GET /api/v1/integrations/whoami/`).

    An optional `locale` field may be provided to set the language context for the response.

    Args:
        body (TokenObtainPairRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TokenObtainPair
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
