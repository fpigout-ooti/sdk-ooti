from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expense_input import ExpenseInput
from ...models.expense_input_request import ExpenseInputRequest
from ...types import Response


def _get_kwargs(
    team_pk: int,
    group_pk: int,
    *,
    body: ExpenseInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/expenses/list/{team_pk}/{group_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
            group_pk=quote(str(group_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ExpenseInput | None:
    if response.status_code == 201:
        response_201 = ExpenseInput.from_dict(response.json())

        return response_201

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
) -> Response[Any | ExpenseInput]:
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
    body: ExpenseInputRequest,
) -> Response[Any | ExpenseInput]:
    """Create an expense

     Create a new expense item within an expense report.

    Each expense has an amount, date, category, and optional receipt file. It can be marked as billable
    (to be invoiced to the client) or payable (reimbursable to the employee).

    The expense must belong to an existing expense report.

    Args:
        team_pk (int):
        group_pk (int):
        body (ExpenseInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        group_pk=group_pk,
        body=body,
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
    body: ExpenseInputRequest,
) -> Any | ExpenseInput | None:
    """Create an expense

     Create a new expense item within an expense report.

    Each expense has an amount, date, category, and optional receipt file. It can be marked as billable
    (to be invoiced to the client) or payable (reimbursable to the employee).

    The expense must belong to an existing expense report.

    Args:
        team_pk (int):
        group_pk (int):
        body (ExpenseInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseInput
    """

    return sync_detailed(
        team_pk=team_pk,
        group_pk=group_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseInputRequest,
) -> Response[Any | ExpenseInput]:
    """Create an expense

     Create a new expense item within an expense report.

    Each expense has an amount, date, category, and optional receipt file. It can be marked as billable
    (to be invoiced to the client) or payable (reimbursable to the employee).

    The expense must belong to an existing expense report.

    Args:
        team_pk (int):
        group_pk (int):
        body (ExpenseInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        group_pk=group_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    group_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseInputRequest,
) -> Any | ExpenseInput | None:
    """Create an expense

     Create a new expense item within an expense report.

    Each expense has an amount, date, category, and optional receipt file. It can be marked as billable
    (to be invoiced to the client) or payable (reimbursable to the employee).

    The expense must belong to an existing expense report.

    Args:
        team_pk (int):
        group_pk (int):
        body (ExpenseInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseInput
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            group_pk=group_pk,
            client=client,
            body=body,
        )
    ).parsed
