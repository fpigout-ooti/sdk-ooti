from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_contact_output_serializer_list_list import (
    PaginatedContactOutputSerializerListList,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    project_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    contact: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    order_by: list[str] | Unset = UNSET,
    category: list[int] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
    is_public: bool | Unset = UNSET,
    is_company: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["team"] = team

    params["project"] = project

    json_contact: list[str] | Unset = UNSET
    if not isinstance(contact, Unset):
        json_contact = contact

    params["contact"] = json_contact

    params["q"] = q

    json_client_query: list[int] | Unset = UNSET
    if not isinstance(client_query, Unset):
        json_client_query = client_query

    params["client"] = json_client_query

    json_order_by: list[str] | Unset = UNSET
    if not isinstance(order_by, Unset):
        json_order_by = order_by

    params["order_by"] = json_order_by

    json_category: list[int] | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = category

    params["category"] = json_category

    json_tags: list[str] | Unset = UNSET
    if not isinstance(tags, Unset):
        json_tags = tags

    params["tags"] = json_tags

    params["is_public"] = is_public

    params["is_company"] = is_company

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/contacts/list/{org_pk}/{project_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
            project_pk=quote(str(project_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedContactOutputSerializerListList | None:
    if response.status_code == 200:
        response_200 = PaginatedContactOutputSerializerListList.from_dict(response.json())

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
) -> Response[Any | PaginatedContactOutputSerializerListList]:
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    contact: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    order_by: list[str] | Unset = UNSET,
    category: list[int] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
    is_public: bool | Unset = UNSET,
    is_company: bool | Unset = UNSET,
) -> Response[Any | PaginatedContactOutputSerializerListList]:
    """List contacts

     Return contacts for the organization with filtering and sorting.

    **Filters:** `client`, `is_public`, `is_company`, `team`, `project`, `category`, `tags`, `q` (free-
    text search), `order_by`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 50. Use `page` and `page_size`.

    Args:
        org_pk (int):
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        contact (list[str] | Unset):
        q (str | Unset):
        client_query (list[int] | Unset):
        order_by (list[str] | Unset):
        category (list[int] | Unset):
        tags (list[str] | Unset):
        is_public (bool | Unset):
        is_company (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedContactOutputSerializerListList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        project_pk=project_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        contact=contact,
        q=q,
        client_query=client_query,
        order_by=order_by,
        category=category,
        tags=tags,
        is_public=is_public,
        is_company=is_company,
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    contact: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    order_by: list[str] | Unset = UNSET,
    category: list[int] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
    is_public: bool | Unset = UNSET,
    is_company: bool | Unset = UNSET,
) -> Any | PaginatedContactOutputSerializerListList | None:
    """List contacts

     Return contacts for the organization with filtering and sorting.

    **Filters:** `client`, `is_public`, `is_company`, `team`, `project`, `category`, `tags`, `q` (free-
    text search), `order_by`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 50. Use `page` and `page_size`.

    Args:
        org_pk (int):
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        contact (list[str] | Unset):
        q (str | Unset):
        client_query (list[int] | Unset):
        order_by (list[str] | Unset):
        category (list[int] | Unset):
        tags (list[str] | Unset):
        is_public (bool | Unset):
        is_company (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedContactOutputSerializerListList
    """

    return sync_detailed(
        org_pk=org_pk,
        project_pk=project_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        contact=contact,
        q=q,
        client_query=client_query,
        order_by=order_by,
        category=category,
        tags=tags,
        is_public=is_public,
        is_company=is_company,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    contact: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    order_by: list[str] | Unset = UNSET,
    category: list[int] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
    is_public: bool | Unset = UNSET,
    is_company: bool | Unset = UNSET,
) -> Response[Any | PaginatedContactOutputSerializerListList]:
    """List contacts

     Return contacts for the organization with filtering and sorting.

    **Filters:** `client`, `is_public`, `is_company`, `team`, `project`, `category`, `tags`, `q` (free-
    text search), `order_by`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 50. Use `page` and `page_size`.

    Args:
        org_pk (int):
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        contact (list[str] | Unset):
        q (str | Unset):
        client_query (list[int] | Unset):
        order_by (list[str] | Unset):
        category (list[int] | Unset):
        tags (list[str] | Unset):
        is_public (bool | Unset):
        is_company (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedContactOutputSerializerListList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        project_pk=project_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        contact=contact,
        q=q,
        client_query=client_query,
        order_by=order_by,
        category=category,
        tags=tags,
        is_public=is_public,
        is_company=is_company,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    project_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    contact: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    client_query: list[int] | Unset = UNSET,
    order_by: list[str] | Unset = UNSET,
    category: list[int] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
    is_public: bool | Unset = UNSET,
    is_company: bool | Unset = UNSET,
) -> Any | PaginatedContactOutputSerializerListList | None:
    """List contacts

     Return contacts for the organization with filtering and sorting.

    **Filters:** `client`, `is_public`, `is_company`, `team`, `project`, `category`, `tags`, `q` (free-
    text search), `order_by`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 50. Use `page` and `page_size`.

    Args:
        org_pk (int):
        project_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        contact (list[str] | Unset):
        q (str | Unset):
        client_query (list[int] | Unset):
        order_by (list[str] | Unset):
        category (list[int] | Unset):
        tags (list[str] | Unset):
        is_public (bool | Unset):
        is_company (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedContactOutputSerializerListList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            project_pk=project_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            team=team,
            project=project,
            contact=contact,
            q=q,
            client_query=client_query,
            order_by=order_by,
            category=category,
            tags=tags,
            is_public=is_public,
            is_company=is_company,
        )
    ).parsed
