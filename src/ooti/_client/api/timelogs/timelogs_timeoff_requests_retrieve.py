from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.time_off_request import TimeOffRequest
from ...types import Response


def _get_kwargs(
    id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/timelogs/timeoff-requests/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TimeOffRequest | None:
    if response.status_code == 200:
        response_200 = TimeOffRequest.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | TimeOffRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | TimeOffRequest]:
    r"""Retrieve a time-off request

     Return a single time-off request, including permission hints (`can_delete`, `can_update`) and
    display fields.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimeOffRequest]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
) -> Any | TimeOffRequest | None:
    r"""Retrieve a time-off request

     Return a single time-off request, including permission hints (`can_delete`, `can_update`) and
    display fields.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimeOffRequest
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | TimeOffRequest]:
    r"""Retrieve a time-off request

     Return a single time-off request, including permission hints (`can_delete`, `can_update`) and
    display fields.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimeOffRequest]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
) -> Any | TimeOffRequest | None:
    r"""Retrieve a time-off request

     Return a single time-off request, including permission hints (`can_delete`, `can_update`) and
    display fields.

    **Lucca / external sync edge cases (response fields):**
    - `can_delete: false` when the request is already validated (`is_validated` is `\"Y\"`), the caller
    lacks delete permission, or `orguser` is unset.
    - `orguser_display: null` when `orguser` is missing (orphaned Lucca leave without a user mapping).
    - **Integrators:** only call `DELETE` when `can_delete` is `true` and `orguser` is set; otherwise
    expect **403 Forbidden** (validated rows cannot be deleted via API).

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimeOffRequest
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
