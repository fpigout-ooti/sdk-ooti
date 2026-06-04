from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.phases_create_response_201 import PhasesCreateResponse201
from ...models.project_phase_input_request import ProjectPhaseInputRequest
from ...types import Response


def _get_kwargs(
    project_pk: int,
    *,
    body: ProjectPhaseInputRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/phases/list/{project_pk}/".format(
            project_pk=quote(str(project_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PhasesCreateResponse201 | None:
    if response.status_code == 201:
        response_201 = PhasesCreateResponse201.from_dict(response.json())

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
) -> Response[Any | PhasesCreateResponse201]:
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
    body: ProjectPhaseInputRequest,
) -> Response[Any | PhasesCreateResponse201]:
    """Create a project phase

     Add a new phase to a project's fee structure.

    **Workflow (fee-structure-first):**
    1. `POST /api/v1/fees/projects/list/{org_pk}/` — create a fee structure (or `GET` the same path and
    pick an existing `id` for the target project)
    2. Note the fee structure `id` from the response
    3. `POST /api/v1/phases/list/{project_pk}/` with required `fee_project` and `name`

    Common phase types include standard architectural stages (e.g., ESQ, APS, APD, PRO, EXE, DET, AOR)
    or custom phases. Each phase defines a percentage of the total fee, start/end dates, and whether
    time can be logged against it.

    **Troubleshooting:** Phases created without a `fee_project` may return 201 but will not appear in
    list responses or the OOTI UI — the list endpoint excludes phases with no fee structure. Always set
    `fee_project` when integrating.

    Args:
        project_pk (int):
        body (ProjectPhaseInputRequest): OpenAPI-only serializer documenting required fields for
            phase create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesCreateResponse201]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseInputRequest,
) -> Any | PhasesCreateResponse201 | None:
    """Create a project phase

     Add a new phase to a project's fee structure.

    **Workflow (fee-structure-first):**
    1. `POST /api/v1/fees/projects/list/{org_pk}/` — create a fee structure (or `GET` the same path and
    pick an existing `id` for the target project)
    2. Note the fee structure `id` from the response
    3. `POST /api/v1/phases/list/{project_pk}/` with required `fee_project` and `name`

    Common phase types include standard architectural stages (e.g., ESQ, APS, APD, PRO, EXE, DET, AOR)
    or custom phases. Each phase defines a percentage of the total fee, start/end dates, and whether
    time can be logged against it.

    **Troubleshooting:** Phases created without a `fee_project` may return 201 but will not appear in
    list responses or the OOTI UI — the list endpoint excludes phases with no fee structure. Always set
    `fee_project` when integrating.

    Args:
        project_pk (int):
        body (ProjectPhaseInputRequest): OpenAPI-only serializer documenting required fields for
            phase create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesCreateResponse201
    """

    return sync_detailed(
        project_pk=project_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseInputRequest,
) -> Response[Any | PhasesCreateResponse201]:
    """Create a project phase

     Add a new phase to a project's fee structure.

    **Workflow (fee-structure-first):**
    1. `POST /api/v1/fees/projects/list/{org_pk}/` — create a fee structure (or `GET` the same path and
    pick an existing `id` for the target project)
    2. Note the fee structure `id` from the response
    3. `POST /api/v1/phases/list/{project_pk}/` with required `fee_project` and `name`

    Common phase types include standard architectural stages (e.g., ESQ, APS, APD, PRO, EXE, DET, AOR)
    or custom phases. Each phase defines a percentage of the total fee, start/end dates, and whether
    time can be logged against it.

    **Troubleshooting:** Phases created without a `fee_project` may return 201 but will not appear in
    list responses or the OOTI UI — the list endpoint excludes phases with no fee structure. Always set
    `fee_project` when integrating.

    Args:
        project_pk (int):
        body (ProjectPhaseInputRequest): OpenAPI-only serializer documenting required fields for
            phase create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PhasesCreateResponse201]
    """

    kwargs = _get_kwargs(
        project_pk=project_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_pk: int,
    *,
    client: AuthenticatedClient,
    body: ProjectPhaseInputRequest,
) -> Any | PhasesCreateResponse201 | None:
    """Create a project phase

     Add a new phase to a project's fee structure.

    **Workflow (fee-structure-first):**
    1. `POST /api/v1/fees/projects/list/{org_pk}/` — create a fee structure (or `GET` the same path and
    pick an existing `id` for the target project)
    2. Note the fee structure `id` from the response
    3. `POST /api/v1/phases/list/{project_pk}/` with required `fee_project` and `name`

    Common phase types include standard architectural stages (e.g., ESQ, APS, APD, PRO, EXE, DET, AOR)
    or custom phases. Each phase defines a percentage of the total fee, start/end dates, and whether
    time can be logged against it.

    **Troubleshooting:** Phases created without a `fee_project` may return 201 but will not appear in
    list responses or the OOTI UI — the list endpoint excludes phases with no fee structure. Always set
    `fee_project` when integrating.

    Args:
        project_pk (int):
        body (ProjectPhaseInputRequest): OpenAPI-only serializer documenting required fields for
            phase create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PhasesCreateResponse201
    """

    return (
        await asyncio_detailed(
            project_pk=project_pk,
            client=client,
            body=body,
        )
    ).parsed
