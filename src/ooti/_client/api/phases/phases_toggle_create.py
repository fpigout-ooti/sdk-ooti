from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.phases_toggle_create_body import PhasesToggleCreateBody
from ...models.phases_toggle_create_response_200 import PhasesToggleCreateResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PhasesToggleCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phases/toggle/",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PhasesToggleCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = PhasesToggleCreateResponse200.from_dict(response.json())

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
) -> Response[Any | PhasesToggleCreateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PhasesToggleCreateBody | Unset = UNSET,
) -> Response[Any | PhasesToggleCreateResponse200]:
    """Toggle phase active status

     Toggle the active status of a phase, area-phase link, zone-phase link, or plan-phase link.

    The `type` field determines what is toggled: `project` (the phase itself), `area`, `zone`, or
    `plan`.

    Args:
        body (PhasesToggleCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesToggleCreateResponse200]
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
    body: PhasesToggleCreateBody | Unset = UNSET,
) -> Any | PhasesToggleCreateResponse200 | None:
    """Toggle phase active status

     Toggle the active status of a phase, area-phase link, zone-phase link, or plan-phase link.

    The `type` field determines what is toggled: `project` (the phase itself), `area`, `zone`, or
    `plan`.

    Args:
        body (PhasesToggleCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesToggleCreateResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PhasesToggleCreateBody | Unset = UNSET,
) -> Response[Any | PhasesToggleCreateResponse200]:
    """Toggle phase active status

     Toggle the active status of a phase, area-phase link, zone-phase link, or plan-phase link.

    The `type` field determines what is toggled: `project` (the phase itself), `area`, `zone`, or
    `plan`.

    Args:
        body (PhasesToggleCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesToggleCreateResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PhasesToggleCreateBody | Unset = UNSET,
) -> Any | PhasesToggleCreateResponse200 | None:
    """Toggle phase active status

     Toggle the active status of a phase, area-phase link, zone-phase link, or plan-phase link.

    The `type` field determines what is toggled: `project` (the phase itself), `area`, `zone`, or
    `plan`.

    Args:
        body (PhasesToggleCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesToggleCreateResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
