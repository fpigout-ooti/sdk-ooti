from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.expense_group_input import ExpenseGroupInput
from ...models.expense_group_input_request import ExpenseGroupInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    body: ExpenseGroupInputRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/expenses/my-groups/list/{team_pk}/".format(
            team_pk=quote(str(team_pk), safe=""),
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
    if response.status_code == 201:
        response_201 = ExpenseGroupInput.from_dict(response.json())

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
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseGroupInputRequest | Unset = UNSET,
) -> Response[Any | ExpenseGroupInput]:
    """Create an expense report

     Create a new expense report (expense group).

    An expense report acts as a container for individual expense items. It can be linked to a project
    and assigned to a specific team member. Individual expenses are added separately after creation.

    Args:
        team_pk (int):
        body (ExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseGroupInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseGroupInputRequest | Unset = UNSET,
) -> Any | ExpenseGroupInput | None:
    """Create an expense report

     Create a new expense report (expense group).

    An expense report acts as a container for individual expense items. It can be linked to a project
    and assigned to a specific team member. Individual expenses are added separately after creation.

    Args:
        team_pk (int):
        body (ExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseGroupInput
    """

    return sync_detailed(
        team_pk=team_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseGroupInputRequest | Unset = UNSET,
) -> Response[Any | ExpenseGroupInput]:
    """Create an expense report

     Create a new expense report (expense group).

    An expense report acts as a container for individual expense items. It can be linked to a project
    and assigned to a specific team member. Individual expenses are added separately after creation.

    Args:
        team_pk (int):
        body (ExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExpenseGroupInput]
    """

    kwargs = _get_kwargs(
        team_pk=team_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ExpenseGroupInputRequest | Unset = UNSET,
) -> Any | ExpenseGroupInput | None:
    """Create an expense report

     Create a new expense report (expense group).

    An expense report acts as a container for individual expense items. It can be linked to a project
    and assigned to a specific team member. Individual expenses are added separately after creation.

    Args:
        team_pk (int):
        body (ExpenseGroupInputRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExpenseGroupInput
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            body=body,
        )
    ).parsed
