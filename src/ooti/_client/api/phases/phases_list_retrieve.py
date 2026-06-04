from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.phases_list_retrieve_response_200 import PhasesListRetrieveResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_pk: int,
    *,
    fee_project: int | Unset = UNSET,
    has_deliverables: bool | Unset = UNSET,
    prod: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["fee_project"] = fee_project

    params["has_deliverables"] = has_deliverables

    params["prod"] = prod

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/phases/list/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PhasesListRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = PhasesListRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | PhasesListRetrieveResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    fee_project: int | Unset = UNSET,
    has_deliverables: bool | Unset = UNSET,
    prod: bool | Unset = UNSET,
) -> Response[Any | PhasesListRetrieveResponse200]:
    """List project phases

     Return phases for a project, optionally filtered.

    **Filters:** `fee_project` (ID of the fee structure), `has_deliverables`, `prod` (exclude advance
    phases when true), `enter_hours`.

    Each phase includes its percentage of the total fee, progress, dates, and associated fee amounts.
    The level of financial detail depends on the caller's permissions.

    Args:
        project_pk (int):
        fee_project (int | Unset):
        has_deliverables (bool | Unset):
        prod (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesListRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        fee_project=fee_project,
        has_deliverables=has_deliverables,
        prod=prod,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    fee_project: int | Unset = UNSET,
    has_deliverables: bool | Unset = UNSET,
    prod: bool | Unset = UNSET,
) -> Any | PhasesListRetrieveResponse200 | None:
    """List project phases

     Return phases for a project, optionally filtered.

    **Filters:** `fee_project` (ID of the fee structure), `has_deliverables`, `prod` (exclude advance
    phases when true), `enter_hours`.

    Each phase includes its percentage of the total fee, progress, dates, and associated fee amounts.
    The level of financial detail depends on the caller's permissions.

    Args:
        project_pk (int):
        fee_project (int | Unset):
        has_deliverables (bool | Unset):
        prod (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesListRetrieveResponse200
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        fee_project=fee_project,
        has_deliverables=has_deliverables,
        prod=prod,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    fee_project: int | Unset = UNSET,
    has_deliverables: bool | Unset = UNSET,
    prod: bool | Unset = UNSET,
) -> Response[Any | PhasesListRetrieveResponse200]:
    """List project phases

     Return phases for a project, optionally filtered.

    **Filters:** `fee_project` (ID of the fee structure), `has_deliverables`, `prod` (exclude advance
    phases when true), `enter_hours`.

    Each phase includes its percentage of the total fee, progress, dates, and associated fee amounts.
    The level of financial detail depends on the caller's permissions.

    Args:
        project_pk (int):
        fee_project (int | Unset):
        has_deliverables (bool | Unset):
        prod (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesListRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        fee_project=fee_project,
        has_deliverables=has_deliverables,
        prod=prod,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    fee_project: int | Unset = UNSET,
    has_deliverables: bool | Unset = UNSET,
    prod: bool | Unset = UNSET,
) -> Any | PhasesListRetrieveResponse200 | None:
    """List project phases

     Return phases for a project, optionally filtered.

    **Filters:** `fee_project` (ID of the fee structure), `has_deliverables`, `prod` (exclude advance
    phases when true), `enter_hours`.

    Each phase includes its percentage of the total fee, progress, dates, and associated fee amounts.
    The level of financial detail depends on the caller's permissions.

    Args:
        project_pk (int):
        fee_project (int | Unset):
        has_deliverables (bool | Unset):
        prod (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesListRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            fee_project=fee_project,
            has_deliverables=has_deliverables,
            prod=prod,
        )
    ).parsed
