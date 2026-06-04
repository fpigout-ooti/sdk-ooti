from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contact_output_serializer_list import ContactOutputSerializerList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    with_custom_fields: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["with_custom_fields"] = with_custom_fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/contacts/{id}/".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ContactOutputSerializerList | None:
    if response.status_code == 200:
        response_200 = ContactOutputSerializerList.from_dict(response.json())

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
) -> Response[Any | ContactOutputSerializerList]:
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
    with_custom_fields: bool | Unset = UNSET,
) -> Response[Any | ContactOutputSerializerList]:
    """Retrieve a contact

     Return full details of a contact, including client associations, categories, and custom fields.

    Access depends on the contact's visibility: public contacts are visible to all members, private
    contacts are visible only to the owner, followers, and administrators.

    Args:
        id (int):
        with_custom_fields (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContactOutputSerializerList]
    """

    kwargs = _get_kwargs(
        id=id,
        with_custom_fields=with_custom_fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    with_custom_fields: bool | Unset = UNSET,
) -> Any | ContactOutputSerializerList | None:
    """Retrieve a contact

     Return full details of a contact, including client associations, categories, and custom fields.

    Access depends on the contact's visibility: public contacts are visible to all members, private
    contacts are visible only to the owner, followers, and administrators.

    Args:
        id (int):
        with_custom_fields (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContactOutputSerializerList
    """

    return sync_detailed(
        id=id,
        client=client,
        with_custom_fields=with_custom_fields,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    with_custom_fields: bool | Unset = UNSET,
) -> Response[Any | ContactOutputSerializerList]:
    """Retrieve a contact

     Return full details of a contact, including client associations, categories, and custom fields.

    Access depends on the contact's visibility: public contacts are visible to all members, private
    contacts are visible only to the owner, followers, and administrators.

    Args:
        id (int):
        with_custom_fields (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContactOutputSerializerList]
    """

    kwargs = _get_kwargs(
        id=id,
        with_custom_fields=with_custom_fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    with_custom_fields: bool | Unset = UNSET,
) -> Any | ContactOutputSerializerList | None:
    """Retrieve a contact

     Return full details of a contact, including client associations, categories, and custom fields.

    Access depends on the contact's visibility: public contacts are visible to all members, private
    contacts are visible only to the owner, followers, and administrators.

    Args:
        id (int):
        with_custom_fields (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContactOutputSerializerList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            with_custom_fields=with_custom_fields,
        )
    ).parsed
