from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.phases_delete_create_body import PhasesDeleteCreateBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_pk: int,
    *,
    body: PhasesDeleteCreateBody | Unset = UNSET,
    fee_project: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["fee_project"] = fee_project

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phases/delete/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any]:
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
    body: PhasesDeleteCreateBody | Unset = UNSET,
    fee_project: str | Unset = UNSET,
) -> Response[Any]:
    """Delete project phases

     Delete all phases within a project, optionally limited to a specific fee structure (`fee_project`
    query parameter).

    This is a destructive operation — deleted phases and their associated data (revisions, budget
    allocations) cannot be recovered.

    Args:
        project_pk (int):
        fee_project (str | Unset):
        body (PhasesDeleteCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
        fee_project=fee_project,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: PhasesDeleteCreateBody | Unset = UNSET,
    fee_project: str | Unset = UNSET,
) -> Response[Any]:
    """Delete project phases

     Delete all phases within a project, optionally limited to a specific fee structure (`fee_project`
    query parameter).

    This is a destructive operation — deleted phases and their associated data (revisions, budget
    allocations) cannot be recovered.

    Args:
        project_pk (int):
        fee_project (str | Unset):
        body (PhasesDeleteCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
        fee_project=fee_project,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
