from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.clients_balance_retrieve_response_200 import ClientsBalanceRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project: str | Unset = UNSET,
    team: str | Unset = UNSET,
    client_query: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["project"] = project

    params["team"] = team

    params["client"] = client_query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/clients/balance/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClientsBalanceRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = ClientsBalanceRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | ClientsBalanceRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    project: str | Unset = UNSET,
    team: str | Unset = UNSET,
    client_query: str | Unset = UNSET,
) -> Response[Any | ClientsBalanceRetrieveResponse200]:
    """Get project balance

     Return the account statement (état de compte) for a project, optionally filtered by team and client.

    The response includes all invoices, payments, and the running balance over time. A `project` query
    parameter is required.

    Args:
        project (str | Unset):
        team (str | Unset):
        client_query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientsBalanceRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        project=project,
        team=team,
        client_query=client_query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    project: str | Unset = UNSET,
    team: str | Unset = UNSET,
    client_query: str | Unset = UNSET,
) -> Any | ClientsBalanceRetrieveResponse200 | None:
    """Get project balance

     Return the account statement (état de compte) for a project, optionally filtered by team and client.

    The response includes all invoices, payments, and the running balance over time. A `project` query
    parameter is required.

    Args:
        project (str | Unset):
        team (str | Unset):
        client_query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientsBalanceRetrieveResponse200
    """

    return sync_detailed(
        client=client,
        project=project,
        team=team,
        client_query=client_query,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    project: str | Unset = UNSET,
    team: str | Unset = UNSET,
    client_query: str | Unset = UNSET,
) -> Response[Any | ClientsBalanceRetrieveResponse200]:
    """Get project balance

     Return the account statement (état de compte) for a project, optionally filtered by team and client.

    The response includes all invoices, payments, and the running balance over time. A `project` query
    parameter is required.

    Args:
        project (str | Unset):
        team (str | Unset):
        client_query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientsBalanceRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        project=project,
        team=team,
        client_query=client_query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    project: str | Unset = UNSET,
    team: str | Unset = UNSET,
    client_query: str | Unset = UNSET,
) -> Any | ClientsBalanceRetrieveResponse200 | None:
    """Get project balance

     Return the account statement (état de compte) for a project, optionally filtered by team and client.

    The response includes all invoices, payments, and the running balance over time. A `project` query
    parameter is required.

    Args:
        project (str | Unset):
        team (str | Unset):
        client_query (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientsBalanceRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            project=project,
            team=team,
            client_query=client_query,
        )
    ).parsed
