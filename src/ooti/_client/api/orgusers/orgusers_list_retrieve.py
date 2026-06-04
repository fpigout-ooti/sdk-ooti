from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.orgusers_list_retrieve_response_200 import OrgusersListRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    team: int | Unset = UNSET,
    not_team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    not_project: int | Unset = UNSET,
    emp_type: str | Unset = UNSET,
    enters_hours: bool | Unset = UNSET,
    is_present: bool | Unset = UNSET,
    is_invited: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    for_project: str | Unset = UNSET,
    validation_settings: str | Unset = UNSET,
    with_all_details: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["team"] = team

    params["not__team"] = not_team

    params["project"] = project

    params["not__project"] = not_project

    params["emp_type"] = emp_type

    params["enters_hours"] = enters_hours

    params["is_present"] = is_present

    params["is_invited"] = is_invited

    params["q"] = q

    params["for_project"] = for_project

    params["validation_settings"] = validation_settings

    params["with_all_details"] = with_all_details

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/orgusers/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OrgusersListRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = OrgusersListRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | OrgusersListRetrieveResponse200]:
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
    team: int | Unset = UNSET,
    not_team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    not_project: int | Unset = UNSET,
    emp_type: str | Unset = UNSET,
    enters_hours: bool | Unset = UNSET,
    is_present: bool | Unset = UNSET,
    is_invited: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    for_project: str | Unset = UNSET,
    validation_settings: str | Unset = UNSET,
    with_all_details: bool | Unset = UNSET,
) -> Response[Any | OrgusersListRetrieveResponse200]:
    """List organization members

     Return members of the organization, with support for filtering and sorting.

    **Filters:** `team`, `not__team` (exclude), `project`, `not__project` (exclude), `emp_type`,
    `enters_hours`, `is_present`, `is_invited`, `q` (free-text search on name, email, phone),
    `for_project`, `validation_settings`, `with_all_details`, `tags`, `department`.

    **Sorting:** Use `sort_by` with any field from the response.

    **Pagination:** Default page size is 50. Use `page` and `page_size` query parameters to control
    pagination.

    Args:
        org_pk (int):
        team (int | Unset):
        not_team (int | Unset):
        project (int | Unset):
        not_project (int | Unset):
        emp_type (str | Unset):
        enters_hours (bool | Unset):
        is_present (bool | Unset):
        is_invited (bool | Unset):
        q (str | Unset):
        for_project (str | Unset):
        validation_settings (str | Unset):
        with_all_details (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrgusersListRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team=team,
        not_team=not_team,
        project=project,
        not_project=not_project,
        emp_type=emp_type,
        enters_hours=enters_hours,
        is_present=is_present,
        is_invited=is_invited,
        q=q,
        for_project=for_project,
        validation_settings=validation_settings,
        with_all_details=with_all_details,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    team: int | Unset = UNSET,
    not_team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    not_project: int | Unset = UNSET,
    emp_type: str | Unset = UNSET,
    enters_hours: bool | Unset = UNSET,
    is_present: bool | Unset = UNSET,
    is_invited: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    for_project: str | Unset = UNSET,
    validation_settings: str | Unset = UNSET,
    with_all_details: bool | Unset = UNSET,
) -> Any | OrgusersListRetrieveResponse200 | None:
    """List organization members

     Return members of the organization, with support for filtering and sorting.

    **Filters:** `team`, `not__team` (exclude), `project`, `not__project` (exclude), `emp_type`,
    `enters_hours`, `is_present`, `is_invited`, `q` (free-text search on name, email, phone),
    `for_project`, `validation_settings`, `with_all_details`, `tags`, `department`.

    **Sorting:** Use `sort_by` with any field from the response.

    **Pagination:** Default page size is 50. Use `page` and `page_size` query parameters to control
    pagination.

    Args:
        org_pk (int):
        team (int | Unset):
        not_team (int | Unset):
        project (int | Unset):
        not_project (int | Unset):
        emp_type (str | Unset):
        enters_hours (bool | Unset):
        is_present (bool | Unset):
        is_invited (bool | Unset):
        q (str | Unset):
        for_project (str | Unset):
        validation_settings (str | Unset):
        with_all_details (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrgusersListRetrieveResponse200
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        team=team,
        not_team=not_team,
        project=project,
        not_project=not_project,
        emp_type=emp_type,
        enters_hours=enters_hours,
        is_present=is_present,
        is_invited=is_invited,
        q=q,
        for_project=for_project,
        validation_settings=validation_settings,
        with_all_details=with_all_details,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    team: int | Unset = UNSET,
    not_team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    not_project: int | Unset = UNSET,
    emp_type: str | Unset = UNSET,
    enters_hours: bool | Unset = UNSET,
    is_present: bool | Unset = UNSET,
    is_invited: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    for_project: str | Unset = UNSET,
    validation_settings: str | Unset = UNSET,
    with_all_details: bool | Unset = UNSET,
) -> Response[Any | OrgusersListRetrieveResponse200]:
    """List organization members

     Return members of the organization, with support for filtering and sorting.

    **Filters:** `team`, `not__team` (exclude), `project`, `not__project` (exclude), `emp_type`,
    `enters_hours`, `is_present`, `is_invited`, `q` (free-text search on name, email, phone),
    `for_project`, `validation_settings`, `with_all_details`, `tags`, `department`.

    **Sorting:** Use `sort_by` with any field from the response.

    **Pagination:** Default page size is 50. Use `page` and `page_size` query parameters to control
    pagination.

    Args:
        org_pk (int):
        team (int | Unset):
        not_team (int | Unset):
        project (int | Unset):
        not_project (int | Unset):
        emp_type (str | Unset):
        enters_hours (bool | Unset):
        is_present (bool | Unset):
        is_invited (bool | Unset):
        q (str | Unset):
        for_project (str | Unset):
        validation_settings (str | Unset):
        with_all_details (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrgusersListRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team=team,
        not_team=not_team,
        project=project,
        not_project=not_project,
        emp_type=emp_type,
        enters_hours=enters_hours,
        is_present=is_present,
        is_invited=is_invited,
        q=q,
        for_project=for_project,
        validation_settings=validation_settings,
        with_all_details=with_all_details,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    team: int | Unset = UNSET,
    not_team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    not_project: int | Unset = UNSET,
    emp_type: str | Unset = UNSET,
    enters_hours: bool | Unset = UNSET,
    is_present: bool | Unset = UNSET,
    is_invited: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    for_project: str | Unset = UNSET,
    validation_settings: str | Unset = UNSET,
    with_all_details: bool | Unset = UNSET,
) -> Any | OrgusersListRetrieveResponse200 | None:
    """List organization members

     Return members of the organization, with support for filtering and sorting.

    **Filters:** `team`, `not__team` (exclude), `project`, `not__project` (exclude), `emp_type`,
    `enters_hours`, `is_present`, `is_invited`, `q` (free-text search on name, email, phone),
    `for_project`, `validation_settings`, `with_all_details`, `tags`, `department`.

    **Sorting:** Use `sort_by` with any field from the response.

    **Pagination:** Default page size is 50. Use `page` and `page_size` query parameters to control
    pagination.

    Args:
        org_pk (int):
        team (int | Unset):
        not_team (int | Unset):
        project (int | Unset):
        not_project (int | Unset):
        emp_type (str | Unset):
        enters_hours (bool | Unset):
        is_present (bool | Unset):
        is_invited (bool | Unset):
        q (str | Unset):
        for_project (str | Unset):
        validation_settings (str | Unset):
        with_all_details (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrgusersListRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            team=team,
            not_team=not_team,
            project=project,
            not_project=not_project,
            emp_type=emp_type,
            enters_hours=enters_hours,
            is_present=is_present,
            is_invited=is_invited,
            q=q,
            for_project=for_project,
            validation_settings=validation_settings,
            with_all_details=with_all_details,
        )
    ).parsed
