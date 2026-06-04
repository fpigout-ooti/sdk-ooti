from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organizations_metrics_retrieve_response_200 import (
    OrganizationsMetricsRetrieveResponse200,
)
from ...types import Response


def _get_kwargs(
    org_pk: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/metrics/{org_pk}/".format(
            org_pk=quote(str(org_pk), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OrganizationsMetricsRetrieveResponse200 | None:
    if response.status_code == 200:
        response_200 = OrganizationsMetricsRetrieveResponse200.from_dict(response.json())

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
) -> Response[Any | OrganizationsMetricsRetrieveResponse200]:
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
) -> Response[Any | OrganizationsMetricsRetrieveResponse200]:
    """Get organization metrics

     Return total member count and active member count for the organization.

    Args:
        org_pk (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationsMetricsRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_pk: int,
    *,
    client: AuthenticatedClient,
) -> Any | OrganizationsMetricsRetrieveResponse200 | None:
    """Get organization metrics

     Return total member count and active member count for the organization.

    Args:
        org_pk (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationsMetricsRetrieveResponse200
    """

    return sync_detailed(
        org_pk=org_pk,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_pk: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | OrganizationsMetricsRetrieveResponse200]:
    """Get organization metrics

     Return total member count and active member count for the organization.

    Args:
        org_pk (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OrganizationsMetricsRetrieveResponse200]
    """

    kwargs = _get_kwargs(
        org_pk=org_pk,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_pk: int,
    *,
    client: AuthenticatedClient,
) -> Any | OrganizationsMetricsRetrieveResponse200 | None:
    """Get organization metrics

     Return total member count and active member count for the organization.

    Args:
        org_pk (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OrganizationsMetricsRetrieveResponse200
    """

    return (
        await asyncio_detailed(
            org_pk=org_pk,
            client=client,
        )
    ).parsed
