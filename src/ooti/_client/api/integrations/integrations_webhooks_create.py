from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_create import WebhookCreate
from ...models.webhook_create_request import WebhookCreateRequest
from ...types import Response


def _get_kwargs(
    *,
    body: WebhookCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/webhooks/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookCreate | None:
    if response.status_code == 201:
        response_201 = WebhookCreate.from_dict(response.json())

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
) -> Response[Any | WebhookCreate]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: WebhookCreateRequest,
) -> Response[Any | WebhookCreate]:
    """Create a webhook

     Register a new webhook endpoint to receive event notifications (JWT admin session).

    For integration-platform subscribe flows, prefer `POST /api/v1/integrations/webhook/subscribe/` with
    an API token from `POST /api/v1/integrations/tokens/`.

    Specify a `target_url` and the `trigger_types` (events) to subscribe to. Valid IDs match `GET
    /api/v1/integrations/webhook/available-triggers/` (`project.created`, `project.updated`,
    `client.created`, `task.created`, `task.completed`). Fee-project, mission, and invoice triggers are
    **not** supported (`fee_project.created`, `fee_project.updated`, `mission.created`,
    `mission.updated`, `invoice.created`, `invoice.paid`). For Make/Zapier/n8n token subscribe flows,
    prefer `POST /api/v1/integrations/webhook/subscribe/`.

    Args:
        body (WebhookCreateRequest): Serializer for creating webhooks

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookCreate]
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
    body: WebhookCreateRequest,
) -> Any | WebhookCreate | None:
    """Create a webhook

     Register a new webhook endpoint to receive event notifications (JWT admin session).

    For integration-platform subscribe flows, prefer `POST /api/v1/integrations/webhook/subscribe/` with
    an API token from `POST /api/v1/integrations/tokens/`.

    Specify a `target_url` and the `trigger_types` (events) to subscribe to. Valid IDs match `GET
    /api/v1/integrations/webhook/available-triggers/` (`project.created`, `project.updated`,
    `client.created`, `task.created`, `task.completed`). Fee-project, mission, and invoice triggers are
    **not** supported (`fee_project.created`, `fee_project.updated`, `mission.created`,
    `mission.updated`, `invoice.created`, `invoice.paid`). For Make/Zapier/n8n token subscribe flows,
    prefer `POST /api/v1/integrations/webhook/subscribe/`.

    Args:
        body (WebhookCreateRequest): Serializer for creating webhooks

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookCreate
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: WebhookCreateRequest,
) -> Response[Any | WebhookCreate]:
    """Create a webhook

     Register a new webhook endpoint to receive event notifications (JWT admin session).

    For integration-platform subscribe flows, prefer `POST /api/v1/integrations/webhook/subscribe/` with
    an API token from `POST /api/v1/integrations/tokens/`.

    Specify a `target_url` and the `trigger_types` (events) to subscribe to. Valid IDs match `GET
    /api/v1/integrations/webhook/available-triggers/` (`project.created`, `project.updated`,
    `client.created`, `task.created`, `task.completed`). Fee-project, mission, and invoice triggers are
    **not** supported (`fee_project.created`, `fee_project.updated`, `mission.created`,
    `mission.updated`, `invoice.created`, `invoice.paid`). For Make/Zapier/n8n token subscribe flows,
    prefer `POST /api/v1/integrations/webhook/subscribe/`.

    Args:
        body (WebhookCreateRequest): Serializer for creating webhooks

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookCreate]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: WebhookCreateRequest,
) -> Any | WebhookCreate | None:
    """Create a webhook

     Register a new webhook endpoint to receive event notifications (JWT admin session).

    For integration-platform subscribe flows, prefer `POST /api/v1/integrations/webhook/subscribe/` with
    an API token from `POST /api/v1/integrations/tokens/`.

    Specify a `target_url` and the `trigger_types` (events) to subscribe to. Valid IDs match `GET
    /api/v1/integrations/webhook/available-triggers/` (`project.created`, `project.updated`,
    `client.created`, `task.created`, `task.completed`). Fee-project, mission, and invoice triggers are
    **not** supported (`fee_project.created`, `fee_project.updated`, `mission.created`,
    `mission.updated`, `invoice.created`, `invoice.paid`). For Make/Zapier/n8n token subscribe flows,
    prefer `POST /api/v1/integrations/webhook/subscribe/`.

    Args:
        body (WebhookCreateRequest): Serializer for creating webhooks

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookCreate
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
