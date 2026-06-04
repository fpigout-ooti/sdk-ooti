from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.timelogs_actions_create_body import TimelogsActionsCreateBody
from ...models.timelogs_actions_create_response_200 import TimelogsActionsCreateResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_pk: int,
    *,
    body: TimelogsActionsCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/timelogs/actions/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TimelogsActionsCreateResponse200 | None:
    if response.status_code == 200:
        response_200 = TimelogsActionsCreateResponse200.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | TimelogsActionsCreateResponse200]:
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
    body: TimelogsActionsCreateBody | Unset = UNSET,
) -> Response[Any | TimelogsActionsCreateResponse200]:
    """Bulk worklog actions (weekly grid & proxy entry)

     Run bulk worklog operations for an organization. Set `action` in the JSON body.

    **Actions:**
    - `create` — enter a **weekly grid** of hours (fields `monday`…`sunday`, optional
    `monday_notes`…`sunday_notes`, plus `week`, `team`, `type`, `project`, `phase`, `orguser`, …). Use
    this for integrators that fill a timesheet on behalf of another member.
    - `update` — patch existing rows: pass `pks` (or `pk_list`) and fields such as `is_draft`,
    `is_validated`, `hours`, `project`, `phase`, …
    - `delete` — remove draft rows listed in `pks`.

    **Proxy entry (create / update / delete for another `orguser`):**
    - Requires team/project permission `manage_worklogs`, **or** org-user flag
    `can_log_hours_for_anybody`, **or** organization admin.
    - Without one of these, you may only change **your own** draft worklogs; otherwise the API returns
    **403**.
    - The target week must be open; closed weeks and accounting periods reject writes.

    **Self-entry:** members logging only their own hours should prefer `POST
    /api/v1/timelogs/worklogs/list/{team_pk}/` (single-day create) instead of proxying another `orguser`
    here.

    Args:
        org_pk (int):
        body (TimelogsActionsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimelogsActionsCreateResponse200]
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
    body: TimelogsActionsCreateBody | Unset = UNSET,
) -> Any | TimelogsActionsCreateResponse200 | None:
    """Bulk worklog actions (weekly grid & proxy entry)

     Run bulk worklog operations for an organization. Set `action` in the JSON body.

    **Actions:**
    - `create` — enter a **weekly grid** of hours (fields `monday`…`sunday`, optional
    `monday_notes`…`sunday_notes`, plus `week`, `team`, `type`, `project`, `phase`, `orguser`, …). Use
    this for integrators that fill a timesheet on behalf of another member.
    - `update` — patch existing rows: pass `pks` (or `pk_list`) and fields such as `is_draft`,
    `is_validated`, `hours`, `project`, `phase`, …
    - `delete` — remove draft rows listed in `pks`.

    **Proxy entry (create / update / delete for another `orguser`):**
    - Requires team/project permission `manage_worklogs`, **or** org-user flag
    `can_log_hours_for_anybody`, **or** organization admin.
    - Without one of these, you may only change **your own** draft worklogs; otherwise the API returns
    **403**.
    - The target week must be open; closed weeks and accounting periods reject writes.

    **Self-entry:** members logging only their own hours should prefer `POST
    /api/v1/timelogs/worklogs/list/{team_pk}/` (single-day create) instead of proxying another `orguser`
    here.

    Args:
        org_pk (int):
        body (TimelogsActionsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimelogsActionsCreateResponse200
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
    body: TimelogsActionsCreateBody | Unset = UNSET,
) -> Response[Any | TimelogsActionsCreateResponse200]:
    """Bulk worklog actions (weekly grid & proxy entry)

     Run bulk worklog operations for an organization. Set `action` in the JSON body.

    **Actions:**
    - `create` — enter a **weekly grid** of hours (fields `monday`…`sunday`, optional
    `monday_notes`…`sunday_notes`, plus `week`, `team`, `type`, `project`, `phase`, `orguser`, …). Use
    this for integrators that fill a timesheet on behalf of another member.
    - `update` — patch existing rows: pass `pks` (or `pk_list`) and fields such as `is_draft`,
    `is_validated`, `hours`, `project`, `phase`, …
    - `delete` — remove draft rows listed in `pks`.

    **Proxy entry (create / update / delete for another `orguser`):**
    - Requires team/project permission `manage_worklogs`, **or** org-user flag
    `can_log_hours_for_anybody`, **or** organization admin.
    - Without one of these, you may only change **your own** draft worklogs; otherwise the API returns
    **403**.
    - The target week must be open; closed weeks and accounting periods reject writes.

    **Self-entry:** members logging only their own hours should prefer `POST
    /api/v1/timelogs/worklogs/list/{team_pk}/` (single-day create) instead of proxying another `orguser`
    here.

    Args:
        org_pk (int):
        body (TimelogsActionsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TimelogsActionsCreateResponse200]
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
    body: TimelogsActionsCreateBody | Unset = UNSET,
) -> Any | TimelogsActionsCreateResponse200 | None:
    """Bulk worklog actions (weekly grid & proxy entry)

     Run bulk worklog operations for an organization. Set `action` in the JSON body.

    **Actions:**
    - `create` — enter a **weekly grid** of hours (fields `monday`…`sunday`, optional
    `monday_notes`…`sunday_notes`, plus `week`, `team`, `type`, `project`, `phase`, `orguser`, …). Use
    this for integrators that fill a timesheet on behalf of another member.
    - `update` — patch existing rows: pass `pks` (or `pk_list`) and fields such as `is_draft`,
    `is_validated`, `hours`, `project`, `phase`, …
    - `delete` — remove draft rows listed in `pks`.

    **Proxy entry (create / update / delete for another `orguser`):**
    - Requires team/project permission `manage_worklogs`, **or** org-user flag
    `can_log_hours_for_anybody`, **or** organization admin.
    - Without one of these, you may only change **your own** draft worklogs; otherwise the API returns
    **403**.
    - The target week must be open; closed weeks and accounting periods reject writes.

    **Self-entry:** members logging only their own hours should prefer `POST
    /api/v1/timelogs/worklogs/list/{team_pk}/` (single-day create) instead of proxying another `orguser`
    here.

    Args:
        org_pk (int):
        body (TimelogsActionsCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TimelogsActionsCreateResponse200
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
            body=body,
        )
    ).parsed
