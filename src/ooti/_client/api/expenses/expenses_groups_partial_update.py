from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expense_group_input import ExpenseGroupInput
from ...models.patched_expense_group_input_request import PatchedExpenseGroupInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    body: PatchedExpenseGroupInputRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/expenses/groups/{id}/".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ExpenseGroupInput | None:
    if response.status_code == 200:
        response_200 = ExpenseGroupInput.from_dict(response.json())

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
) -> Response[Any | ExpenseGroupInput]:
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
    body: PatchedExpenseGroupInputRequest | Unset = UNSET,
) -> Response[Any | ExpenseGroupInput]:
    """Manage expense reports (expense groups).

    An expense report groups individual expenses submitted by a team member
    for reimbursement. Reports follow a validation workflow: draft,
    pending review, validated (or rejected), reimbursed.

    Expense reports can be linked to projects for cost tracking and
    optionally billed to clients.

    Args:
        id (int):
        body (PatchedExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseGroupInput]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedExpenseGroupInputRequest | Unset = UNSET,
) -> Any | ExpenseGroupInput | None:
    """Manage expense reports (expense groups).

    An expense report groups individual expenses submitted by a team member
    for reimbursement. Reports follow a validation workflow: draft,
    pending review, validated (or rejected), reimbursed.

    Expense reports can be linked to projects for cost tracking and
    optionally billed to clients.

    Args:
        id (int):
        body (PatchedExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseGroupInput
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedExpenseGroupInputRequest | Unset = UNSET,
) -> Response[Any | ExpenseGroupInput]:
    """Manage expense reports (expense groups).

    An expense report groups individual expenses submitted by a team member
    for reimbursement. Reports follow a validation workflow: draft,
    pending review, validated (or rejected), reimbursed.

    Expense reports can be linked to projects for cost tracking and
    optionally billed to clients.

    Args:
        id (int):
        body (PatchedExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseGroupInput]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PatchedExpenseGroupInputRequest | Unset = UNSET,
) -> Any | ExpenseGroupInput | None:
    """Manage expense reports (expense groups).

    An expense report groups individual expenses submitted by a team member
    for reimbursement. Reports follow a validation workflow: draft,
    pending review, validated (or rejected), reimbursed.

    Expense reports can be linked to projects for cost tracking and
    optionally billed to clients.

    Args:
        id (int):
        body (PatchedExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseGroupInput
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
