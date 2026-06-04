from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_project_phase_projections_output_list import (
    PaginatedProjectPhaseProjectionsOutputList,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/phases/projections/list/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedProjectPhaseProjectionsOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedProjectPhaseProjectionsOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedProjectPhaseProjectionsOutputList]:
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedProjectPhaseProjectionsOutputList]:
    """List phase projections

     Return monthly revenue projections for a project's phases.

    Projections split phase fees across months based on configurable forecast types. They provide
    planned, actual, and projected (self-correcting) revenue perspectives for financial planning.

    Args:
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedProjectPhaseProjectionsOutputList]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedProjectPhaseProjectionsOutputList | None:
    """List phase projections

     Return monthly revenue projections for a project's phases.

    Projections split phase fees across months based on configurable forecast types. They provide
    planned, actual, and projected (self-correcting) revenue perspectives for financial planning.

    Args:
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedProjectPhaseProjectionsOutputList
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedProjectPhaseProjectionsOutputList]:
    """List phase projections

     Return monthly revenue projections for a project's phases.

    Projections split phase fees across months based on configurable forecast types. They provide
    planned, actual, and projected (self-correcting) revenue perspectives for financial planning.

    Args:
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedProjectPhaseProjectionsOutputList]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedProjectPhaseProjectionsOutputList | None:
    """List phase projections

     Return monthly revenue projections for a project's phases.

    Projections split phase fees across months based on configurable forecast types. They provide
    planned, actual, and projected (self-correcting) revenue perspectives for financial planning.

    Args:
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedProjectPhaseProjectionsOutputList
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
        )
    ).parsed
