from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_contractor_output_list import PaginatedContractorOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    filter_project: str | Unset = UNSET,
    year: str | Unset = UNSET,
    fee_project: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["filter_project"] = filter_project

    params["year"] = year

    params["fee_project"] = fee_project

    params["q"] = q

    json_type_: list[str] | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    json_tags: list[str] | Unset = UNSET
    if not isinstance(tags, Unset):
        json_tags = tags

    params["tags"] = json_tags

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/contracts/contractor/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedContractorOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedContractorOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedContractorOutputList]:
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
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    filter_project: str | Unset = UNSET,
    year: str | Unset = UNSET,
    fee_project: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
) -> Response[Any | PaginatedContractorOutputList]:
    """List contractors

     Return contractors for the organization.

    **Filters:** `is_internal`, `is_company`, `currency`, `identity_team`, `tags`, `project`,
    `filter_project`, `fee_project`, `type` (multi-value: co, sub, direct-sub), `q` (free-text search),
    `year`, `department`.

    Results include all contractors the caller has permission to view based on team and project-level
    permissions.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        filter_project (str | Unset):
        year (str | Unset):
        fee_project (str | Unset):
        q (str | Unset):
        type_ (list[str] | Unset):
        tags (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedContractorOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        filter_project=filter_project,
        year=year,
        fee_project=fee_project,
        q=q,
        type_=type_,
        tags=tags,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    filter_project: str | Unset = UNSET,
    year: str | Unset = UNSET,
    fee_project: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
) -> Any | PaginatedContractorOutputList | None:
    """List contractors

     Return contractors for the organization.

    **Filters:** `is_internal`, `is_company`, `currency`, `identity_team`, `tags`, `project`,
    `filter_project`, `fee_project`, `type` (multi-value: co, sub, direct-sub), `q` (free-text search),
    `year`, `department`.

    Results include all contractors the caller has permission to view based on team and project-level
    permissions.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        filter_project (str | Unset):
        year (str | Unset):
        fee_project (str | Unset):
        q (str | Unset):
        type_ (list[str] | Unset):
        tags (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedContractorOutputList
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        filter_project=filter_project,
        year=year,
        fee_project=fee_project,
        q=q,
        type_=type_,
        tags=tags,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    filter_project: str | Unset = UNSET,
    year: str | Unset = UNSET,
    fee_project: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
) -> Response[Any | PaginatedContractorOutputList]:
    """List contractors

     Return contractors for the organization.

    **Filters:** `is_internal`, `is_company`, `currency`, `identity_team`, `tags`, `project`,
    `filter_project`, `fee_project`, `type` (multi-value: co, sub, direct-sub), `q` (free-text search),
    `year`, `department`.

    Results include all contractors the caller has permission to view based on team and project-level
    permissions.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        filter_project (str | Unset):
        year (str | Unset):
        fee_project (str | Unset):
        q (str | Unset):
        type_ (list[str] | Unset):
        tags (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedContractorOutputList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        filter_project=filter_project,
        year=year,
        fee_project=fee_project,
        q=q,
        type_=type_,
        tags=tags,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    filter_project: str | Unset = UNSET,
    year: str | Unset = UNSET,
    fee_project: str | Unset = UNSET,
    q: str | Unset = UNSET,
    type_: list[str] | Unset = UNSET,
    tags: list[str] | Unset = UNSET,
) -> Any | PaginatedContractorOutputList | None:
    """List contractors

     Return contractors for the organization.

    **Filters:** `is_internal`, `is_company`, `currency`, `identity_team`, `tags`, `project`,
    `filter_project`, `fee_project`, `type` (multi-value: co, sub, direct-sub), `q` (free-text search),
    `year`, `department`.

    Results include all contractors the caller has permission to view based on team and project-level
    permissions.

    Args:
        org_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        filter_project (str | Unset):
        year (str | Unset):
        fee_project (str | Unset):
        q (str | Unset):
        type_ (list[str] | Unset):
        tags (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedContractorOutputList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            filter_project=filter_project,
            year=year,
            fee_project=fee_project,
            q=q,
            type_=type_,
            tags=tags,
        )
    ).parsed
