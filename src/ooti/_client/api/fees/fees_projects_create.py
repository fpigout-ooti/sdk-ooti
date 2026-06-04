from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.fee_project_input import FeeProjectInput
from ...models.fee_project_input_request import FeeProjectInputRequest
from ...types import Response


def _get_kwargs(
    org_pk: int,
    *,
    body: FeeProjectInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/fees/projects/list/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | FeeProjectInput | None:
    if response.status_code == 201:
        response_201 = FeeProjectInput.from_dict(response.json())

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
) -> Response[Any | FeeProjectInput]:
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
    body: FeeProjectInputRequest,
) -> Response[Any | FeeProjectInput]:
    """Create a fee structure

     Create a new fee structure for a project.

    This initialises the fee grouping to which phases and their fee allocations will be attached. Create
    the fee structure **before** adding phases.

    **Minimum recommended payload:** `project`, `title`, `calculation_method`, and `cost`. The
    `calculation_method` drives how fees are derived (`manual`, `fees`, `zones`, `hours`, `scheduling`,
    `cost_brackets`).

    **Updates:** Use `PATCH /api/v1/fees/projects/{pk}/` to adjust amounts, calculation method, or
    archival state after creation — full replacement via PUT is not exposed.

    Args:
        org_pk (int):
        body (FeeProjectInputRequest): OpenAPI-only serializer documenting the minimum viable fee-
            structure payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FeeProjectInput]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: FeeProjectInputRequest,
) -> Any | FeeProjectInput | None:
    """Create a fee structure

     Create a new fee structure for a project.

    This initialises the fee grouping to which phases and their fee allocations will be attached. Create
    the fee structure **before** adding phases.

    **Minimum recommended payload:** `project`, `title`, `calculation_method`, and `cost`. The
    `calculation_method` drives how fees are derived (`manual`, `fees`, `zones`, `hours`, `scheduling`,
    `cost_brackets`).

    **Updates:** Use `PATCH /api/v1/fees/projects/{pk}/` to adjust amounts, calculation method, or
    archival state after creation — full replacement via PUT is not exposed.

    Args:
        org_pk (int):
        body (FeeProjectInputRequest): OpenAPI-only serializer documenting the minimum viable fee-
            structure payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FeeProjectInput
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: FeeProjectInputRequest,
) -> Response[Any | FeeProjectInput]:
    """Create a fee structure

     Create a new fee structure for a project.

    This initialises the fee grouping to which phases and their fee allocations will be attached. Create
    the fee structure **before** adding phases.

    **Minimum recommended payload:** `project`, `title`, `calculation_method`, and `cost`. The
    `calculation_method` drives how fees are derived (`manual`, `fees`, `zones`, `hours`, `scheduling`,
    `cost_brackets`).

    **Updates:** Use `PATCH /api/v1/fees/projects/{pk}/` to adjust amounts, calculation method, or
    archival state after creation — full replacement via PUT is not exposed.

    Args:
        org_pk (int):
        body (FeeProjectInputRequest): OpenAPI-only serializer documenting the minimum viable fee-
            structure payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FeeProjectInput]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
    body: FeeProjectInputRequest,
) -> Any | FeeProjectInput | None:
    """Create a fee structure

     Create a new fee structure for a project.

    This initialises the fee grouping to which phases and their fee allocations will be attached. Create
    the fee structure **before** adding phases.

    **Minimum recommended payload:** `project`, `title`, `calculation_method`, and `cost`. The
    `calculation_method` drives how fees are derived (`manual`, `fees`, `zones`, `hours`, `scheduling`,
    `cost_brackets`).

    **Updates:** Use `PATCH /api/v1/fees/projects/{pk}/` to adjust amounts, calculation method, or
    archival state after creation — full replacement via PUT is not exposed.

    Args:
        org_pk (int):
        body (FeeProjectInputRequest): OpenAPI-only serializer documenting the minimum viable fee-
            structure payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FeeProjectInput
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
        )
    ).parsed
