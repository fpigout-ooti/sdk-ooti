from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_input import ProjectInput
from ...models.project_input_request import ProjectInputRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    team_pk: int,
    *,
    body: ProjectInputRequest,
    status: list[str] | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/projects/list/{org_pk}/{team_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
            team_pk=quote(str(team_pk), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ProjectInput | None:
    if response.status_code == 201:
        response_201 = ProjectInput.from_dict(response.json())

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
) -> Response[Any | ProjectInput]:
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
    body: ProjectInputRequest,
    status: list[str] | Unset = UNSET,
) -> Response[Any | ProjectInput]:
    """Create a project

     Create a new project within a team.

    A project typically starts as a lead (prospect stage) and progresses through the lifecycle. Required
    fields include a title and a team. Optional fields include client, dates, currency, and tags.

    Creating a project also initialises associated fee structures and, optionally, standard
    architectural phases.

    Args:
        org_pk (int):
        team_pk (int):
        status (list[str] | Unset):
        body (ProjectInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectInput]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team_pk=team_pk,
        body=body,
        status=status,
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
    body: ProjectInputRequest,
    status: list[str] | Unset = UNSET,
) -> Any | ProjectInput | None:
    """Create a project

     Create a new project within a team.

    A project typically starts as a lead (prospect stage) and progresses through the lifecycle. Required
    fields include a title and a team. Optional fields include client, dates, currency, and tags.

    Creating a project also initialises associated fee structures and, optionally, standard
    architectural phases.

    Args:
        org_pk (int):
        team_pk (int):
        status (list[str] | Unset):
        body (ProjectInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectInput
    """

    return sync_detailed(
        org_pk=org_pk,
        team_pk=team_pk,
        client=client,
        body=body,
        status=status,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectInputRequest,
    status: list[str] | Unset = UNSET,
) -> Response[Any | ProjectInput]:
    """Create a project

     Create a new project within a team.

    A project typically starts as a lead (prospect stage) and progresses through the lifecycle. Required
    fields include a title and a team. Optional fields include client, dates, currency, and tags.

    Creating a project also initialises associated fee structures and, optionally, standard
    architectural phases.

    Args:
        org_pk (int):
        team_pk (int):
        status (list[str] | Unset):
        body (ProjectInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProjectInput]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        team_pk=team_pk,
        body=body,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    team_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectInputRequest,
    status: list[str] | Unset = UNSET,
) -> Any | ProjectInput | None:
    """Create a project

     Create a new project within a team.

    A project typically starts as a lead (prospect stage) and progresses through the lifecycle. Required
    fields include a title and a team. Optional fields include client, dates, currency, and tags.

    Creating a project also initialises associated fee structures and, optionally, standard
    architectural phases.

    Args:
        org_pk (int):
        team_pk (int):
        status (list[str] | Unset):
        body (ProjectInputRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProjectInput
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            team_pk=team_pk,
            client=client,
            body=body,
            status=status,
        )
    ).parsed
