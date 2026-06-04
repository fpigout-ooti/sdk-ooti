from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contact_output_serializer_list import ContactOutputSerializerList
from ...models.contact_output_serializer_list_request import ContactOutputSerializerListRequest
from ...types import Response


def _get_kwargs(
    org_pk: int,
    project_pk: int,
    *,
    body: ContactOutputSerializerListRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/contacts/list/{org_pk}/{project_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
            project_pk=quote(str(project_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ContactOutputSerializerList | None:
    if response.status_code == 201:
        response_201 = ContactOutputSerializerList.from_dict(response.json())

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
) -> Response[Any | ContactOutputSerializerList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ContactOutputSerializerListRequest,
) -> Response[Any | ContactOutputSerializerList]:
    """Create a contact

     Create a new contact within the organization.

    Contacts can be individuals or companies (`is_company`). They can be linked to clients and projects
    during creation. A photo can be uploaded as part of the request.

    Args:
        org_pk (int):
        project_pk (int):
        body (ContactOutputSerializerListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContactOutputSerializerList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        project_pk=project_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ContactOutputSerializerListRequest,
) -> Any | ContactOutputSerializerList | None:
    """Create a contact

     Create a new contact within the organization.

    Contacts can be individuals or companies (`is_company`). They can be linked to clients and projects
    during creation. A photo can be uploaded as part of the request.

    Args:
        org_pk (int):
        project_pk (int):
        body (ContactOutputSerializerListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContactOutputSerializerList
    """

    return sync_detailed(
        org_pk=org_pk,
        project_pk=project_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ContactOutputSerializerListRequest,
) -> Response[Any | ContactOutputSerializerList]:
    """Create a contact

     Create a new contact within the organization.

    Contacts can be individuals or companies (`is_company`). They can be linked to clients and projects
    during creation. A photo can be uploaded as part of the request.

    Args:
        org_pk (int):
        project_pk (int):
        body (ContactOutputSerializerListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ContactOutputSerializerList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        project_pk=project_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ContactOutputSerializerListRequest,
) -> Any | ContactOutputSerializerList | None:
    """Create a contact

     Create a new contact within the organization.

    Contacts can be individuals or companies (`is_company`). They can be linked to clients and projects
    during creation. A photo can be uploaded as part of the request.

    Args:
        org_pk (int):
        project_pk (int):
        body (ContactOutputSerializerListRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ContactOutputSerializerList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            project_pk=project_pk,
            client=client,
            body=body,
        )
    ).parsed
