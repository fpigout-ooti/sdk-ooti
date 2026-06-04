from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_expense_output_list import PaginatedExpenseOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    group_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    category: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_payable: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["project"] = project

    params["orguser"] = orguser

    params["category"] = category

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["is_billable"] = is_billable

    params["is_payable"] = is_payable

    params["is_draft"] = is_draft

    params["is_validated"] = is_validated

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/expenses/list/{team_pk}/{group_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
            group_pk=quote(str(group_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedExpenseOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedExpenseOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedExpenseOutputList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    category: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_payable: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
) -> Response[Any | PaginatedExpenseOutputList]:
    """List expenses

     Return individual expense items for the organization.

    **Filters:** `orguser`, `category`, `expense_category`, `is_billable`, `is_billed`, `phase`,
    `project`, `expense_group`, `team`, `start_date`/`end_date` (by expense date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        group_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        category (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_billable (bool | Unset):
        is_payable (bool | Unset):
        is_draft (bool | Unset):
        is_validated (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedExpenseOutputList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        group_pk=group_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        project=project,
        orguser=orguser,
        category=category,
        start_date=start_date,
        end_date=end_date,
        is_billable=is_billable,
        is_payable=is_payable,
        is_draft=is_draft,
        is_validated=is_validated,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    category: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_payable: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
) -> Any | PaginatedExpenseOutputList | None:
    """List expenses

     Return individual expense items for the organization.

    **Filters:** `orguser`, `category`, `expense_category`, `is_billable`, `is_billed`, `phase`,
    `project`, `expense_group`, `team`, `start_date`/`end_date` (by expense date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        group_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        category (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_billable (bool | Unset):
        is_payable (bool | Unset):
        is_draft (bool | Unset):
        is_validated (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedExpenseOutputList
    """

    return sync_detailed(
        team_pk=team_pk,
        group_pk=group_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        project=project,
        orguser=orguser,
        category=category,
        start_date=start_date,
        end_date=end_date,
        is_billable=is_billable,
        is_payable=is_payable,
        is_draft=is_draft,
        is_validated=is_validated,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    category: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_payable: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
) -> Response[Any | PaginatedExpenseOutputList]:
    """List expenses

     Return individual expense items for the organization.

    **Filters:** `orguser`, `category`, `expense_category`, `is_billable`, `is_billed`, `phase`,
    `project`, `expense_group`, `team`, `start_date`/`end_date` (by expense date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        group_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        category (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_billable (bool | Unset):
        is_payable (bool | Unset):
        is_draft (bool | Unset):
        is_validated (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedExpenseOutputList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        group_pk=group_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        project=project,
        orguser=orguser,
        category=category,
        start_date=start_date,
        end_date=end_date,
        is_billable=is_billable,
        is_payable=is_payable,
        is_draft=is_draft,
        is_validated=is_validated,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    category: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_billable: bool | Unset = UNSET,
    is_payable: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
) -> Any | PaginatedExpenseOutputList | None:
    """List expenses

     Return individual expense items for the organization.

    **Filters:** `orguser`, `category`, `expense_category`, `is_billable`, `is_billed`, `phase`,
    `project`, `expense_group`, `team`, `start_date`/`end_date` (by expense date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        group_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        category (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_billable (bool | Unset):
        is_payable (bool | Unset):
        is_draft (bool | Unset):
        is_validated (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedExpenseOutputList
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            group_pk=group_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            project=project,
            orguser=orguser,
            category=category,
            start_date=start_date,
            end_date=end_date,
            is_billable=is_billable,
            is_payable=is_payable,
            is_draft=is_draft,
            is_validated=is_validated,
        )
    ).parsed
