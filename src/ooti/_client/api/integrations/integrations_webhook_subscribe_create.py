from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_webhook_subscribe_create_body import (
    IntegrationsWebhookSubscribeCreateBody,
)
from ...models.integrations_webhook_subscribe_create_response_200 import (
    IntegrationsWebhookSubscribeCreateResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: IntegrationsWebhookSubscribeCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/integrations/webhook/subscribe/",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | IntegrationsWebhookSubscribeCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = IntegrationsWebhookSubscribeCreateResponse200.from_dict(response.json())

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
) -> Response[Any | IntegrationsWebhookSubscribeCreateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsWebhookSubscribeCreateBody | Unset = UNSET,
) -> Response[Any | IntegrationsWebhookSubscribeCreateResponse200]:
    """Subscribe to webhook events

     Register a webhook URL to receive notifications for a specific event type. The platform is auto-
    detected from the URL.

    **Authentication:** API token only — `X-API-Token: <token>`. JWT (`Authorization: JWT …`) does
    **not** work here; JWT-only or missing-token requests return **401** or **403**.

    **Obtain a token:** `POST /api/v1/integrations/tokens/` (org admin + JWT). The web-app Integrations
    UI is optional and plan-dependent; the API path is reliable on every plan.

    **Verify first:** `GET /api/v1/integrations/whoami/` with the same header.

    **Required fields:** `trigger_type`, `hookUrl`.

    **Optional fields:** `platform` (auto-detected if not provided).

    **Trigger catalog:** only IDs returned by `GET /api/v1/integrations/webhook/available-triggers/` can
    be subscribed. Supported today: `project.created`, `project.updated`, `client.created`,
    `task.created`, `task.completed`. **Not supported** (reject at subscribe, no outbound events):
    `fee_project.created`, `fee_project.updated`, `mission.created`, `mission.updated`,
    `invoice.created`, `invoice.paid` — including all fee-project / mission and invoice webhook types.

    Args:
        body (IntegrationsWebhookSubscribeCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWebhookSubscribeCreateResponse200]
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
    body: IntegrationsWebhookSubscribeCreateBody | Unset = UNSET,
) -> Any | IntegrationsWebhookSubscribeCreateResponse200 | None:
    """Subscribe to webhook events

     Register a webhook URL to receive notifications for a specific event type. The platform is auto-
    detected from the URL.

    **Authentication:** API token only — `X-API-Token: <token>`. JWT (`Authorization: JWT …`) does
    **not** work here; JWT-only or missing-token requests return **401** or **403**.

    **Obtain a token:** `POST /api/v1/integrations/tokens/` (org admin + JWT). The web-app Integrations
    UI is optional and plan-dependent; the API path is reliable on every plan.

    **Verify first:** `GET /api/v1/integrations/whoami/` with the same header.

    **Required fields:** `trigger_type`, `hookUrl`.

    **Optional fields:** `platform` (auto-detected if not provided).

    **Trigger catalog:** only IDs returned by `GET /api/v1/integrations/webhook/available-triggers/` can
    be subscribed. Supported today: `project.created`, `project.updated`, `client.created`,
    `task.created`, `task.completed`. **Not supported** (reject at subscribe, no outbound events):
    `fee_project.created`, `fee_project.updated`, `mission.created`, `mission.updated`,
    `invoice.created`, `invoice.paid` — including all fee-project / mission and invoice webhook types.

    Args:
        body (IntegrationsWebhookSubscribeCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWebhookSubscribeCreateResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsWebhookSubscribeCreateBody | Unset = UNSET,
) -> Response[Any | IntegrationsWebhookSubscribeCreateResponse200]:
    """Subscribe to webhook events

     Register a webhook URL to receive notifications for a specific event type. The platform is auto-
    detected from the URL.

    **Authentication:** API token only — `X-API-Token: <token>`. JWT (`Authorization: JWT …`) does
    **not** work here; JWT-only or missing-token requests return **401** or **403**.

    **Obtain a token:** `POST /api/v1/integrations/tokens/` (org admin + JWT). The web-app Integrations
    UI is optional and plan-dependent; the API path is reliable on every plan.

    **Verify first:** `GET /api/v1/integrations/whoami/` with the same header.

    **Required fields:** `trigger_type`, `hookUrl`.

    **Optional fields:** `platform` (auto-detected if not provided).

    **Trigger catalog:** only IDs returned by `GET /api/v1/integrations/webhook/available-triggers/` can
    be subscribed. Supported today: `project.created`, `project.updated`, `client.created`,
    `task.created`, `task.completed`. **Not supported** (reject at subscribe, no outbound events):
    `fee_project.created`, `fee_project.updated`, `mission.created`, `mission.updated`,
    `invoice.created`, `invoice.paid` — including all fee-project / mission and invoice webhook types.

    Args:
        body (IntegrationsWebhookSubscribeCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | IntegrationsWebhookSubscribeCreateResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: IntegrationsWebhookSubscribeCreateBody | Unset = UNSET,
) -> Any | IntegrationsWebhookSubscribeCreateResponse200 | None:
    """Subscribe to webhook events

     Register a webhook URL to receive notifications for a specific event type. The platform is auto-
    detected from the URL.

    **Authentication:** API token only — `X-API-Token: <token>`. JWT (`Authorization: JWT …`) does
    **not** work here; JWT-only or missing-token requests return **401** or **403**.

    **Obtain a token:** `POST /api/v1/integrations/tokens/` (org admin + JWT). The web-app Integrations
    UI is optional and plan-dependent; the API path is reliable on every plan.

    **Verify first:** `GET /api/v1/integrations/whoami/` with the same header.

    **Required fields:** `trigger_type`, `hookUrl`.

    **Optional fields:** `platform` (auto-detected if not provided).

    **Trigger catalog:** only IDs returned by `GET /api/v1/integrations/webhook/available-triggers/` can
    be subscribed. Supported today: `project.created`, `project.updated`, `client.created`,
    `task.created`, `task.completed`. **Not supported** (reject at subscribe, no outbound events):
    `fee_project.created`, `fee_project.updated`, `mission.created`, `mission.updated`,
    `invoice.created`, `invoice.paid` — including all fee-project / mission and invoice webhook types.

    Args:
        body (IntegrationsWebhookSubscribeCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | IntegrationsWebhookSubscribeCreateResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
