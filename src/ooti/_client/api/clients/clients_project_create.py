from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_client_input import ProjectClientInput
from ...models.project_client_input_request import ProjectClientInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    body: ProjectClientInputRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/clients/project/list/{org_pk}/".format(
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
) -> Any | ProjectClientInput | None:
    if response.status_code == 201:
        response_201 = ProjectClientInput.from_dict(response.json())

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
) -> Response[Any | ProjectClientInput]:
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
    body: ProjectClientInputRequest | Unset = UNSET,
) -> Response[Any | ProjectClientInput]:
    """Link a client to a project

     Associate a client with a project.

    When multi-payer billing is enabled, multiple clients can be linked to the same project with
    different fee split percentages. Without multi-payer billing, only one client per project is
    allowed.

    Args:
        org_pk (int):
        body (ProjectClientInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectClientInput]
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
    body: ProjectClientInputRequest | Unset = UNSET,
) -> Any | ProjectClientInput | None:
    """Link a client to a project

     Associate a client with a project.

    When multi-payer billing is enabled, multiple clients can be linked to the same project with
    different fee split percentages. Without multi-payer billing, only one client per project is
    allowed.

    Args:
        org_pk (int):
        body (ProjectClientInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectClientInput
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
    body: ProjectClientInputRequest | Unset = UNSET,
) -> Response[Any | ProjectClientInput]:
    """Link a client to a project

     Associate a client with a project.

    When multi-payer billing is enabled, multiple clients can be linked to the same project with
    different fee split percentages. Without multi-payer billing, only one client per project is
    allowed.

    Args:
        org_pk (int):
        body (ProjectClientInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectClientInput]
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
    body: ProjectClientInputRequest | Unset = UNSET,
) -> Any | ProjectClientInput | None:
    """Link a client to a project

     Associate a client with a project.

    When multi-payer billing is enabled, multiple clients can be linked to the same project with
    different fee split percentages. Without multi-payer billing, only one client per project is
    allowed.

    Args:
        org_pk (int):
        body (ProjectClientInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectClientInput
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
        )
    ).parsed
