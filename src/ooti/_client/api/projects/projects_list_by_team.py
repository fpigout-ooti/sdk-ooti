from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_project_output_member_list import PaginatedProjectOutputMemberList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    team_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    billing_team: int | Unset = UNSET,
    project_tags: int | Unset = UNSET,
    has_ffne: bool | Unset = UNSET,
    with_tags: bool | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    status: list[str] | Unset = UNSET,
    with_planning: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["team"] = team

    params["billing_team"] = billing_team

    params["project_tags"] = project_tags

    params["has_ffne"] = has_ffne

    params["with_tags"] = with_tags

    params["is_archived"] = is_archived

    params["is_billable"] = is_billable

    params["is_active"] = is_active

    params["q"] = q

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["with_planning"] = with_planning

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/projects/list/{org_pk}/{team_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedProjectOutputMemberList | None:
    if response.status_code == 200:
        response_200 = PaginatedProjectOutputMemberList.from_dict(response.json())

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
) -> Response[Any | PaginatedProjectOutputMemberList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    billing_team: int | Unset = UNSET,
    project_tags: int | Unset = UNSET,
    has_ffne: bool | Unset = UNSET,
    with_tags: bool | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    status: list[str] | Unset = UNSET,
    with_planning: bool | Unset = UNSET,
) -> Response[Any | PaginatedProjectOutputMemberList]:
    """List projects

     Return projects for the organization, with filtering and sorting.

    **Filters:** `team`, `status` (multi-value), `client`, `client_group`, `is_active`, `is_archived`,
    `q` (search by title), `billing_team`, `has_ffne`, `is_refused`, `stage`, `signed`, `with_planning`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 200. Use `page` and `page_size`.

    **Business context:**
    - Projects with `is_lead=true` are in the pre-sales pipeline (prospect/commercial stages).
    - Projects with `signed=true` are active engagements.
    - Archived projects are excluded by default unless `is_archived=true` or `is_archived=all`.

    Args:
        org_pk (int):
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        billing_team (int | Unset):
        project_tags (int | Unset):
        has_ffne (bool | Unset):
        with_tags (bool | Unset):
        is_archived (bool | Unset):
        is_billable (bool | Unset):
        is_active (bool | Unset):
        q (str | Unset):
        status (list[str] | Unset):
        with_planning (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedProjectOutputMemberList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        billing_team=billing_team,
        project_tags=project_tags,
        has_ffne=has_ffne,
        with_tags=with_tags,
        is_archived=is_archived,
        is_billable=is_billable,
        is_active=is_active,
        q=q,
        status=status,
        with_planning=with_planning,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    billing_team: int | Unset = UNSET,
    project_tags: int | Unset = UNSET,
    has_ffne: bool | Unset = UNSET,
    with_tags: bool | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    status: list[str] | Unset = UNSET,
    with_planning: bool | Unset = UNSET,
) -> Any | PaginatedProjectOutputMemberList | None:
    """List projects

     Return projects for the organization, with filtering and sorting.

    **Filters:** `team`, `status` (multi-value), `client`, `client_group`, `is_active`, `is_archived`,
    `q` (search by title), `billing_team`, `has_ffne`, `is_refused`, `stage`, `signed`, `with_planning`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 200. Use `page` and `page_size`.

    **Business context:**
    - Projects with `is_lead=true` are in the pre-sales pipeline (prospect/commercial stages).
    - Projects with `signed=true` are active engagements.
    - Archived projects are excluded by default unless `is_archived=true` or `is_archived=all`.

    Args:
        org_pk (int):
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        billing_team (int | Unset):
        project_tags (int | Unset):
        has_ffne (bool | Unset):
        with_tags (bool | Unset):
        is_archived (bool | Unset):
        is_billable (bool | Unset):
        is_active (bool | Unset):
        q (str | Unset):
        status (list[str] | Unset):
        with_planning (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedProjectOutputMemberList
    """

    return sync_detailed(
        org_pk=org_pk,
        team_pk=team_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        billing_team=billing_team,
        project_tags=project_tags,
        has_ffne=has_ffne,
        with_tags=with_tags,
        is_archived=is_archived,
        is_billable=is_billable,
        is_active=is_active,
        q=q,
        status=status,
        with_planning=with_planning,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    billing_team: int | Unset = UNSET,
    project_tags: int | Unset = UNSET,
    has_ffne: bool | Unset = UNSET,
    with_tags: bool | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    status: list[str] | Unset = UNSET,
    with_planning: bool | Unset = UNSET,
) -> Response[Any | PaginatedProjectOutputMemberList]:
    """List projects

     Return projects for the organization, with filtering and sorting.

    **Filters:** `team`, `status` (multi-value), `client`, `client_group`, `is_active`, `is_archived`,
    `q` (search by title), `billing_team`, `has_ffne`, `is_refused`, `stage`, `signed`, `with_planning`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 200. Use `page` and `page_size`.

    **Business context:**
    - Projects with `is_lead=true` are in the pre-sales pipeline (prospect/commercial stages).
    - Projects with `signed=true` are active engagements.
    - Archived projects are excluded by default unless `is_archived=true` or `is_archived=all`.

    Args:
        org_pk (int):
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        billing_team (int | Unset):
        project_tags (int | Unset):
        has_ffne (bool | Unset):
        with_tags (bool | Unset):
        is_archived (bool | Unset):
        is_billable (bool | Unset):
        is_active (bool | Unset):
        q (str | Unset):
        status (list[str] | Unset):
        with_planning (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedProjectOutputMemberList]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        billing_team=billing_team,
        project_tags=project_tags,
        has_ffne=has_ffne,
        with_tags=with_tags,
        is_archived=is_archived,
        is_billable=is_billable,
        is_active=is_active,
        q=q,
        status=status,
        with_planning=with_planning,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    billing_team: int | Unset = UNSET,
    project_tags: int | Unset = UNSET,
    has_ffne: bool | Unset = UNSET,
    with_tags: bool | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    status: list[str] | Unset = UNSET,
    with_planning: bool | Unset = UNSET,
) -> Any | PaginatedProjectOutputMemberList | None:
    """List projects

     Return projects for the organization, with filtering and sorting.

    **Filters:** `team`, `status` (multi-value), `client`, `client_group`, `is_active`, `is_archived`,
    `q` (search by title), `billing_team`, `has_ffne`, `is_refused`, `stage`, `signed`, `with_planning`.

    **Sorting:** Use `sort_by` with any response field.

    **Pagination:** Default page size is 200. Use `page` and `page_size`.

    **Business context:**
    - Projects with `is_lead=true` are in the pre-sales pipeline (prospect/commercial stages).
    - Projects with `signed=true` are active engagements.
    - Archived projects are excluded by default unless `is_archived=true` or `is_archived=all`.

    Args:
        org_pk (int):
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        billing_team (int | Unset):
        project_tags (int | Unset):
        has_ffne (bool | Unset):
        with_tags (bool | Unset):
        is_archived (bool | Unset):
        is_billable (bool | Unset):
        is_active (bool | Unset):
        q (str | Unset):
        status (list[str] | Unset):
        with_planning (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedProjectOutputMemberList
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            team_pk=team_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            team=team,
            billing_team=billing_team,
            project_tags=project_tags,
            has_ffne=has_ffne,
            with_tags=with_tags,
            is_archived=is_archived,
            is_billable=is_billable,
            is_active=is_active,
            q=q,
            status=status,
            with_planning=with_planning,
        )
    ).parsed
