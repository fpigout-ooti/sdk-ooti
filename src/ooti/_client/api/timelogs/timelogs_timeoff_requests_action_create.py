from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.time_off_request import TimeOffRequest
from ...models.timelogs_timeoff_requests_action_create_body import (
    TimelogsTimeoffRequestsActionCreateBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    team_pk: int,
    *,
    body: TimelogsTimeoffRequestsActionCreateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/timelogs/timeoff-requests/action/{team_pk}/".format(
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
) -> Any | list[TimeOffRequest] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = TimeOffRequest.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[TimeOffRequest]]:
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
    body: TimelogsTimeoffRequestsActionCreateBody | Unset = UNSET,
) -> Response[Any | list[TimeOffRequest]]:
    """Bulk validate/reject time-off requests

     Apply a validation action to multiple time-off requests at once.

    Send a `pk_list` of request IDs along with `is_validated` (`Y` to approve, `N` to reject) or
    `is_treated` (to mark as processed).

    Designated validators can only act on requests from their assigned validatees.

    Args:
        team_pk (int):
        body (TimelogsTimeoffRequestsActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[TimeOffRequest]]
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
    body: TimelogsTimeoffRequestsActionCreateBody | Unset = UNSET,
) -> Any | list[TimeOffRequest] | None:
    """Bulk validate/reject time-off requests

     Apply a validation action to multiple time-off requests at once.

    Send a `pk_list` of request IDs along with `is_validated` (`Y` to approve, `N` to reject) or
    `is_treated` (to mark as processed).

    Designated validators can only act on requests from their assigned validatees.

    Args:
        team_pk (int):
        body (TimelogsTimeoffRequestsActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[TimeOffRequest]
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
    body: TimelogsTimeoffRequestsActionCreateBody | Unset = UNSET,
) -> Response[Any | list[TimeOffRequest]]:
    """Bulk validate/reject time-off requests

     Apply a validation action to multiple time-off requests at once.

    Send a `pk_list` of request IDs along with `is_validated` (`Y` to approve, `N` to reject) or
    `is_treated` (to mark as processed).

    Designated validators can only act on requests from their assigned validatees.

    Args:
        team_pk (int):
        body (TimelogsTimeoffRequestsActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[TimeOffRequest]]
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
    body: TimelogsTimeoffRequestsActionCreateBody | Unset = UNSET,
) -> Any | list[TimeOffRequest] | None:
    """Bulk validate/reject time-off requests

     Apply a validation action to multiple time-off requests at once.

    Send a `pk_list` of request IDs along with `is_validated` (`Y` to approve, `N` to reject) or
    `is_treated` (to mark as processed).

    Designated validators can only act on requests from their assigned validatees.

    Args:
        team_pk (int):
        body (TimelogsTimeoffRequestsActionCreateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[TimeOffRequest]
    """

    return (
        await asyncio_detailed(
            team_pk=team_pk,
            client=client,
            body=body,
        )
    ).parsed
