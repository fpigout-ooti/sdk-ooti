from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_task_queryset_output_list import PaginatedTaskQuerysetOutputList
from ...models.project_phase_task_template_list_input_request import (
    ProjectPhaseTaskTemplateListInputRequest,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    body: ProjectPhaseTaskTemplateListInputRequest,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phases/{id}/apply-task-template/".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedTaskQuerysetOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedTaskQuerysetOutputList.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PaginatedTaskQuerysetOutputList]:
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
    body: ProjectPhaseTaskTemplateListInputRequest,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedTaskQuerysetOutputList]:
    """Apply a task template to a phase

     Create tasks in this phase from a predefined task template list.

    **Required field:** `task_template_list` (ID of the template list to apply).

    Args:
        id (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        body (ProjectPhaseTaskTemplateListInputRequest): Parse the apply task template params

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedTaskQuerysetOutputList]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseTaskTemplateListInputRequest,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedTaskQuerysetOutputList | None:
    """Apply a task template to a phase

     Create tasks in this phase from a predefined task template list.

    **Required field:** `task_template_list` (ID of the template list to apply).

    Args:
        id (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        body (ProjectPhaseTaskTemplateListInputRequest): Parse the apply task template params

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedTaskQuerysetOutputList
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        ordering=ordering,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseTaskTemplateListInputRequest,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Response[Any | PaginatedTaskQuerysetOutputList]:
    """Apply a task template to a phase

     Create tasks in this phase from a predefined task template list.

    **Required field:** `task_template_list` (ID of the template list to apply).

    Args:
        id (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        body (ProjectPhaseTaskTemplateListInputRequest): Parse the apply task template params

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedTaskQuerysetOutputList]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        ordering=ordering,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseTaskTemplateListInputRequest,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
) -> Any | PaginatedTaskQuerysetOutputList | None:
    """Apply a task template to a phase

     Create tasks in this phase from a predefined task template list.

    **Required field:** `task_template_list` (ID of the template list to apply).

    Args:
        id (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        body (ProjectPhaseTaskTemplateListInputRequest): Parse the apply task template params

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedTaskQuerysetOutputList
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            ordering=ordering,
            page=page,
            page_size=page_size,
        )
    ).parsed
