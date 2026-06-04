from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook import Webhook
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
        "url": "/api/v1/integrations/webhooks/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[Webhook] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Webhook.from_dict(response_200_item_data)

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
) -> Response[Any | list[Webhook]]:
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
) -> Response[Any | list[Webhook]]:
    """List webhooks

     Return all active webhooks configured for the organization.

    These are org-managed webhook records (JWT-authenticated admin API). For Make.com/Zapier dynamic
    subscription during app setup, use `POST /api/v1/integrations/webhook/subscribe/` with **API token**
    auth (`X-API-Token`) — see token creation at `POST /api/v1/integrations/tokens/`.

    Only administrators can manage webhooks.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Webhook]]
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
) -> Any | list[Webhook] | None:
    """List webhooks

     Return all active webhooks configured for the organization.

    These are org-managed webhook records (JWT-authenticated admin API). For Make.com/Zapier dynamic
    subscription during app setup, use `POST /api/v1/integrations/webhook/subscribe/` with **API token**
    auth (`X-API-Token`) — see token creation at `POST /api/v1/integrations/tokens/`.

    Only administrators can manage webhooks.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Webhook]
    """

    return sync_detailed(
        client=client,
        ordering=ordering,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
) -> Response[Any | list[Webhook]]:
    """List webhooks

     Return all active webhooks configured for the organization.

    These are org-managed webhook records (JWT-authenticated admin API). For Make.com/Zapier dynamic
    subscription during app setup, use `POST /api/v1/integrations/webhook/subscribe/` with **API token**
    auth (`X-API-Token`) — see token creation at `POST /api/v1/integrations/tokens/`.

    Only administrators can manage webhooks.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Webhook]]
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
) -> Any | list[Webhook] | None:
    """List webhooks

     Return all active webhooks configured for the organization.

    These are org-managed webhook records (JWT-authenticated admin API). For Make.com/Zapier dynamic
    subscription during app setup, use `POST /api/v1/integrations/webhook/subscribe/` with **API token**
    auth (`X-API-Token`) — see token creation at `POST /api/v1/integrations/tokens/`.

    Only administrators can manage webhooks.

    Args:
        ordering (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Webhook]
    """

    return (
        await asyncio_detailed(
            client=client,
            ordering=ordering,
        )
    ).parsed
