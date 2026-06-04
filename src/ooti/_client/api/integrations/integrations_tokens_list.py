from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_token import ApiToken
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ordering: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/tokens/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[ApiToken] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ApiToken.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[ApiToken]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Response[Any | list[ApiToken]]:
    """List API tokens

     Return all API tokens for the organization, ordered by creation date.

    API tokens provide programmatic access for integration platforms (Make.com, Zapier, n8n). Use them
    with `X-API-Token` on `/api/v1/integrations/whoami/` and `/api/v1/integrations/webhook/subscribe/` —
    not with JWT.

    Authenticate to this endpoint with JWT from `POST /api/v1/token-auth/`. Only administrators can
    manage API tokens.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ApiToken]]
    """

    kwargs = _get_kwargs(
        ordering=ordering,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Any | list[ApiToken] | None:
    """List API tokens

     Return all API tokens for the organization, ordered by creation date.

    API tokens provide programmatic access for integration platforms (Make.com, Zapier, n8n). Use them
    with `X-API-Token` on `/api/v1/integrations/whoami/` and `/api/v1/integrations/webhook/subscribe/` —
    not with JWT.

    Authenticate to this endpoint with JWT from `POST /api/v1/token-auth/`. Only administrators can
    manage API tokens.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ApiToken]
    """

    return sync_detailed(
        client=client,
        ordering=ordering,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Response[Any | list[ApiToken]]:
    """List API tokens

     Return all API tokens for the organization, ordered by creation date.

    API tokens provide programmatic access for integration platforms (Make.com, Zapier, n8n). Use them
    with `X-API-Token` on `/api/v1/integrations/whoami/` and `/api/v1/integrations/webhook/subscribe/` —
    not with JWT.

    Authenticate to this endpoint with JWT from `POST /api/v1/token-auth/`. Only administrators can
    manage API tokens.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ApiToken]]
    """

    kwargs = _get_kwargs(
        ordering=ordering,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Any | list[ApiToken] | None:
    """List API tokens

     Return all API tokens for the organization, ordered by creation date.

    API tokens provide programmatic access for integration platforms (Make.com, Zapier, n8n). Use them
    with `X-API-Token` on `/api/v1/integrations/whoami/` and `/api/v1/integrations/webhook/subscribe/` —
    not with JWT.

    Authenticate to this endpoint with JWT from `POST /api/v1/token-auth/`. Only administrators can
    manage API tokens.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ApiToken]
    """

    return (
        await asyncio_detailed(
            client=client,
            ordering=ordering,
        )
    ).parsed
