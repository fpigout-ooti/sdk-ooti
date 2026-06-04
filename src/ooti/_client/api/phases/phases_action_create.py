from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.action_phase import ActionPhase
from ...models.phases_action_create_body import PhasesActionCreateBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    body: PhasesActionCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phases/action/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[ActionPhase] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ActionPhase.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[ActionPhase]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: PhasesActionCreateBody | Unset = UNSET,
) -> Response[Any | list[ActionPhase]]:
    """Bulk phase actions

     Apply a bulk action to a set of phases.

    **Supported actions:**
    - `update_user_pct` — set budget allocation percentage for users
    - `reset_user_pct` — reset user budget allocations
    - `revision` — record a progress revision for selected phases
    - `update_tax_codes` — update tax codes on phases
    - `update_dates` — update start/end dates for phases
    - Generic multi-select actions (tag, archive, etc.)

    Args:
        org_pk (int):
        body (PhasesActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ActionPhase]]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: PhasesActionCreateBody | Unset = UNSET,
) -> Any | list[ActionPhase] | None:
    """Bulk phase actions

     Apply a bulk action to a set of phases.

    **Supported actions:**
    - `update_user_pct` — set budget allocation percentage for users
    - `reset_user_pct` — reset user budget allocations
    - `revision` — record a progress revision for selected phases
    - `update_tax_codes` — update tax codes on phases
    - `update_dates` — update start/end dates for phases
    - Generic multi-select actions (tag, archive, etc.)

    Args:
        org_pk (int):
        body (PhasesActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ActionPhase]
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: PhasesActionCreateBody | Unset = UNSET,
) -> Response[Any | list[ActionPhase]]:
    """Bulk phase actions

     Apply a bulk action to a set of phases.

    **Supported actions:**
    - `update_user_pct` — set budget allocation percentage for users
    - `reset_user_pct` — reset user budget allocations
    - `revision` — record a progress revision for selected phases
    - `update_tax_codes` — update tax codes on phases
    - `update_dates` — update start/end dates for phases
    - Generic multi-select actions (tag, archive, etc.)

    Args:
        org_pk (int):
        body (PhasesActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ActionPhase]]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: PhasesActionCreateBody | Unset = UNSET,
) -> Any | list[ActionPhase] | None:
    """Bulk phase actions

     Apply a bulk action to a set of phases.

    **Supported actions:**
    - `update_user_pct` — set budget allocation percentage for users
    - `reset_user_pct` — reset user budget allocations
    - `revision` — record a progress revision for selected phases
    - `update_tax_codes` — update tax codes on phases
    - `update_dates` — update start/end dates for phases
    - Generic multi-select actions (tag, archive, etc.)

    Args:
        org_pk (int):
        body (PhasesActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ActionPhase]
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
        )
    ).parsed
