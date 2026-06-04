from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_favorite_input_request import ProjectFavoriteInputRequest
from ...models.projects_favorite_create_response_200 import ProjectsFavoriteCreateResponse200
from ...types import Response


def _get_kwargs(
    project_pk: int,
    *,
    body: ProjectFavoriteInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/projects/favorite/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ProjectsFavoriteCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = ProjectsFavoriteCreateResponse200.from_dict(response.json())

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
) -> Response[Any | ProjectsFavoriteCreateResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectFavoriteInputRequest,
) -> Response[Any | ProjectsFavoriteCreateResponse200]:
    """Toggle project favorite

     Add or remove a project from the current user's favorites.

    Send `is_favorite: true` to add, `is_favorite: false` to remove.

    Args:
        project_pk (int):
        body (ProjectFavoriteInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectsFavoriteCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectFavoriteInputRequest,
) -> Any | ProjectsFavoriteCreateResponse200 | None:
    """Toggle project favorite

     Add or remove a project from the current user's favorites.

    Send `is_favorite: true` to add, `is_favorite: false` to remove.

    Args:
        project_pk (int):
        body (ProjectFavoriteInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectsFavoriteCreateResponse200
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectFavoriteInputRequest,
) -> Response[Any | ProjectsFavoriteCreateResponse200]:
    """Toggle project favorite

     Add or remove a project from the current user's favorites.

    Send `is_favorite: true` to add, `is_favorite: false` to remove.

    Args:
        project_pk (int):
        body (ProjectFavoriteInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectsFavoriteCreateResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectFavoriteInputRequest,
) -> Any | ProjectsFavoriteCreateResponse200 | None:
    """Toggle project favorite

     Add or remove a project from the current user's favorites.

    Send `is_favorite: true` to add, `is_favorite: false` to remove.

    Args:
        project_pk (int):
        body (ProjectFavoriteInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectsFavoriteCreateResponse200
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            body=body,
        )
    ).parsed
