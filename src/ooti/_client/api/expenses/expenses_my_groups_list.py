from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_expense_group_output_list import PaginatedExpenseGroupOutputList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_billed: bool | Unset = UNSET,
    is_reimbursed: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    is_reviewed: bool | Unset = UNSET,
    q: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ordering"] = ordering

    params["page"] = page

    params["page_size"] = page_size

    params["team"] = team

    params["project"] = project

    params["orguser"] = orguser

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["status"] = status

    params["is_paid"] = is_paid

    params["is_billed"] = is_billed

    params["is_reimbursed"] = is_reimbursed

    params["is_validated"] = is_validated

    params["is_draft"] = is_draft

    params["inbox_type"] = inbox_type

    params["is_reviewed"] = is_reviewed

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/expenses/my-groups/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedExpenseGroupOutputList | None:
    if response.status_code == 200:
        response_200 = PaginatedExpenseGroupOutputList.from_dict(response.json())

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
) -> Response[Any | PaginatedExpenseGroupOutputList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_billed: bool | Unset = UNSET,
    is_reimbursed: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    is_reviewed: bool | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[Any | PaginatedExpenseGroupOutputList]:
    """List expense reports

     Return expense reports for the organization, optionally filtered.

    **Filters:** `project`, `orguser`, `is_paid`, `is_billed`, `is_reimbursed`, `is_validated`,
    `is_draft`, `team`, `start_date`/`end_date` (by creation date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        is_paid (bool | Unset):
        is_billed (bool | Unset):
        is_reimbursed (bool | Unset):
        is_validated (bool | Unset):
        is_draft (bool | Unset):
        inbox_type (str | Unset):
        is_reviewed (bool | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedExpenseGroupOutputList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        orguser=orguser,
        start_date=start_date,
        end_date=end_date,
        status=status,
        is_paid=is_paid,
        is_billed=is_billed,
        is_reimbursed=is_reimbursed,
        is_validated=is_validated,
        is_draft=is_draft,
        inbox_type=inbox_type,
        is_reviewed=is_reviewed,
        q=q,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_billed: bool | Unset = UNSET,
    is_reimbursed: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    is_reviewed: bool | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Any | PaginatedExpenseGroupOutputList | None:
    """List expense reports

     Return expense reports for the organization, optionally filtered.

    **Filters:** `project`, `orguser`, `is_paid`, `is_billed`, `is_reimbursed`, `is_validated`,
    `is_draft`, `team`, `start_date`/`end_date` (by creation date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        is_paid (bool | Unset):
        is_billed (bool | Unset):
        is_reimbursed (bool | Unset):
        is_validated (bool | Unset):
        is_draft (bool | Unset):
        inbox_type (str | Unset):
        is_reviewed (bool | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedExpenseGroupOutputList
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        orguser=orguser,
        start_date=start_date,
        end_date=end_date,
        status=status,
        is_paid=is_paid,
        is_billed=is_billed,
        is_reimbursed=is_reimbursed,
        is_validated=is_validated,
        is_draft=is_draft,
        inbox_type=inbox_type,
        is_reviewed=is_reviewed,
        q=q,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_billed: bool | Unset = UNSET,
    is_reimbursed: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    is_reviewed: bool | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[Any | PaginatedExpenseGroupOutputList]:
    """List expense reports

     Return expense reports for the organization, optionally filtered.

    **Filters:** `project`, `orguser`, `is_paid`, `is_billed`, `is_reimbursed`, `is_validated`,
    `is_draft`, `team`, `start_date`/`end_date` (by creation date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        is_paid (bool | Unset):
        is_billed (bool | Unset):
        is_reimbursed (bool | Unset):
        is_validated (bool | Unset):
        is_draft (bool | Unset):
        inbox_type (str | Unset):
        is_reviewed (bool | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedExpenseGroupOutputList]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        ordering=ordering,
        page=page,
        page_size=page_size,
        team=team,
        project=project,
        orguser=orguser,
        start_date=start_date,
        end_date=end_date,
        status=status,
        is_paid=is_paid,
        is_billed=is_billed,
        is_reimbursed=is_reimbursed,
        is_validated=is_validated,
        is_draft=is_draft,
        inbox_type=inbox_type,
        is_reviewed=is_reviewed,
        q=q,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    ordering: str | Unset = UNSET,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    team: int | Unset = UNSET,
    project: int | Unset = UNSET,
    orguser: int | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    status: str | Unset = UNSET,
    is_paid: bool | Unset = UNSET,
    is_billed: bool | Unset = UNSET,
    is_reimbursed: bool | Unset = UNSET,
    is_validated: bool | Unset = UNSET,
    is_draft: bool | Unset = UNSET,
    inbox_type: str | Unset = UNSET,
    is_reviewed: bool | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Any | PaginatedExpenseGroupOutputList | None:
    """List expense reports

     Return expense reports for the organization, optionally filtered.

    **Filters:** `project`, `orguser`, `is_paid`, `is_billed`, `is_reimbursed`, `is_validated`,
    `is_draft`, `team`, `start_date`/`end_date` (by creation date).

    **Pagination:** Default page size is 20.

    Args:
        team_pk (int):
        ordering (str | Unset):
        page (int | Unset):
        page_size (int | Unset):
        team (int | Unset):
        project (int | Unset):
        orguser (int | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        status (str | Unset):
        is_paid (bool | Unset):
        is_billed (bool | Unset):
        is_reimbursed (bool | Unset):
        is_validated (bool | Unset):
        is_draft (bool | Unset):
        inbox_type (str | Unset):
        is_reviewed (bool | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedExpenseGroupOutputList
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            ordering=ordering,
            page=page,
            page_size=page_size,
            team=team,
            project=project,
            orguser=orguser,
            start_date=start_date,
            end_date=end_date,
            status=status,
            is_paid=is_paid,
            is_billed=is_billed,
            is_reimbursed=is_reimbursed,
            is_validated=is_validated,
            is_draft=is_draft,
            inbox_type=inbox_type,
            is_reviewed=is_reviewed,
            q=q,
        )
    ).parsed
