from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.projects_cities_retrieve_response_200 import ProjectsCitiesRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    is_grouped: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["is_grouped"] = is_grouped

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/projects/cities/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ProjectsCitiesRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = ProjectsCitiesRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | ProjectsCitiesRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    is_grouped: bool | Unset = UNSET,
) -> Response[Any | ProjectsCitiesRetrieveResponse200]:
    """List project cities

     Return distinct city names from the organization's projects.

    Useful for autocomplete and filtering. Use `is_grouped=true` (default) to group by city name.

    Args:
        is_grouped (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectsCitiesRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        is_grouped=is_grouped,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    is_grouped: bool | Unset = UNSET,
) -> Any | ProjectsCitiesRetrieveResponse200 | None:
    """List project cities

     Return distinct city names from the organization's projects.

    Useful for autocomplete and filtering. Use `is_grouped=true` (default) to group by city name.

    Args:
        is_grouped (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectsCitiesRetrieveResponse200
    """

    return sync_detailed(
        client=client,
        is_grouped=is_grouped,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    is_grouped: bool | Unset = UNSET,
) -> Response[Any | ProjectsCitiesRetrieveResponse200]:
    """List project cities

     Return distinct city names from the organization's projects.

    Useful for autocomplete and filtering. Use `is_grouped=true` (default) to group by city name.

    Args:
        is_grouped (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectsCitiesRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        is_grouped=is_grouped,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    is_grouped: bool | Unset = UNSET,
) -> Any | ProjectsCitiesRetrieveResponse200 | None:
    """List project cities

     Return distinct city names from the organization's projects.

    Useful for autocomplete and filtering. Use `is_grouped=true` (default) to group by city name.

    Args:
        is_grouped (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectsCitiesRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            is_grouped=is_grouped,
        )
    ).parsed
