from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_webhook_available_triggers_retrieve_response_200 import (
    IntegrationsWebhookAvailableTriggersRetrieveResponse200,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/webhook/available-triggers/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsWebhookAvailableTriggersRetrieveResponse200.from_dict(
            response.json()
        )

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
) -> Response[Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200]:
    """List available webhook trigger types

     Authoritative catalog at `GET /api/v1/integrations/webhook/available-triggers/` — lists webhook
    `trigger_type` values for integration platforms (Make.com, Zapier, n8n).

    **Authentication:** `X-API-Token: <token>` (same as subscribe).

    **Supported trigger IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported — do not subscribe or expect delivery for:** `fee_project.created`,
    `fee_project.updated`, `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid`. Fee-
    project (fee structure) and mission lifecycle events are not emitted by OOTI webhooks today; invoice
    events are also unavailable despite similar naming in other products.

    Use this endpoint (not fee/mission/invoice paths in the schema) when wiring automations — only
    listed IDs are valid for `POST /api/v1/integrations/webhook/subscribe/`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200 | None:
    """List available webhook trigger types

     Authoritative catalog at `GET /api/v1/integrations/webhook/available-triggers/` — lists webhook
    `trigger_type` values for integration platforms (Make.com, Zapier, n8n).

    **Authentication:** `X-API-Token: <token>` (same as subscribe).

    **Supported trigger IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported — do not subscribe or expect delivery for:** `fee_project.created`,
    `fee_project.updated`, `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid`. Fee-
    project (fee structure) and mission lifecycle events are not emitted by OOTI webhooks today; invoice
    events are also unavailable despite similar naming in other products.

    Use this endpoint (not fee/mission/invoice paths in the schema) when wiring automations — only
    listed IDs are valid for `POST /api/v1/integrations/webhook/subscribe/`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200]:
    """List available webhook trigger types

     Authoritative catalog at `GET /api/v1/integrations/webhook/available-triggers/` — lists webhook
    `trigger_type` values for integration platforms (Make.com, Zapier, n8n).

    **Authentication:** `X-API-Token: <token>` (same as subscribe).

    **Supported trigger IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported — do not subscribe or expect delivery for:** `fee_project.created`,
    `fee_project.updated`, `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid`. Fee-
    project (fee structure) and mission lifecycle events are not emitted by OOTI webhooks today; invoice
    events are also unavailable despite similar naming in other products.

    Use this endpoint (not fee/mission/invoice paths in the schema) when wiring automations — only
    listed IDs are valid for `POST /api/v1/integrations/webhook/subscribe/`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200 | None:
    """List available webhook trigger types

     Authoritative catalog at `GET /api/v1/integrations/webhook/available-triggers/` — lists webhook
    `trigger_type` values for integration platforms (Make.com, Zapier, n8n).

    **Authentication:** `X-API-Token: <token>` (same as subscribe).

    **Supported trigger IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported — do not subscribe or expect delivery for:** `fee_project.created`,
    `fee_project.updated`, `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid`. Fee-
    project (fee structure) and mission lifecycle events are not emitted by OOTI webhooks today; invoice
    events are also unavailable despite similar naming in other products.

    Use this endpoint (not fee/mission/invoice paths in the schema) when wiring automations — only
    listed IDs are valid for `POST /api/v1/integrations/webhook/subscribe/`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWebhookAvailableTriggersRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
