from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook import Webhook
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/integrations/webhooks/available-events/",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Webhook | None:
    if response.status_code == 200:
        response_200 = Webhook.from_dict(response.json())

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
) -> Response[Any | Webhook]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | Webhook]:
    """List available webhook events (JWT admin)

     Return event types that can be stored on org webhooks (JWT admin API).

    For integration platforms using API tokens, the authoritative catalog is `GET
    /api/v1/integrations/webhook/available-triggers/`.

    **Supported IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported** (cannot subscribe, no delivery): `fee_project.created`, `fee_project.updated`,
    `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid` — fee-project / mission /
    invoice webhook types are not implemented.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Webhook]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Any | Webhook | None:
    """List available webhook events (JWT admin)

     Return event types that can be stored on org webhooks (JWT admin API).

    For integration platforms using API tokens, the authoritative catalog is `GET
    /api/v1/integrations/webhook/available-triggers/`.

    **Supported IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported** (cannot subscribe, no delivery): `fee_project.created`, `fee_project.updated`,
    `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid` — fee-project / mission /
    invoice webhook types are not implemented.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Webhook
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | Webhook]:
    """List available webhook events (JWT admin)

     Return event types that can be stored on org webhooks (JWT admin API).

    For integration platforms using API tokens, the authoritative catalog is `GET
    /api/v1/integrations/webhook/available-triggers/`.

    **Supported IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported** (cannot subscribe, no delivery): `fee_project.created`, `fee_project.updated`,
    `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid` — fee-project / mission /
    invoice webhook types are not implemented.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Webhook]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Any | Webhook | None:
    """List available webhook events (JWT admin)

     Return event types that can be stored on org webhooks (JWT admin API).

    For integration platforms using API tokens, the authoritative catalog is `GET
    /api/v1/integrations/webhook/available-triggers/`.

    **Supported IDs:** `project.created`, `project.updated`, `client.created`, `task.created`,
    `task.completed`.

    **Not supported** (cannot subscribe, no delivery): `fee_project.created`, `fee_project.updated`,
    `mission.created`, `mission.updated`, `invoice.created`, `invoice.paid` — fee-project / mission /
    invoice webhook types are not implemented.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Webhook
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
