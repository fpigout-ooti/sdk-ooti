"""Opt-in live smoke tests against a real OOTI environment.

These are skipped unless ``OOTI_EMAIL`` and ``OOTI_PASSWORD`` are set. The
target host defaults to production and can be overridden with ``OOTI_BASE_URL``
(point this at staging in CI). Run explicitly with::

    uv run pytest tests/test_integration_smoke.py -m integration
"""

from __future__ import annotations

import os

import pytest

from ooti import DEFAULT_BASE_URL, Ooti
from ooti._client.api.clients import clients_list
from ooti._client.api.projects import projects_list

pytestmark = pytest.mark.integration

_HAVE_CREDS = bool(os.environ.get("OOTI_EMAIL") and os.environ.get("OOTI_PASSWORD"))
skip_without_creds = pytest.mark.skipif(not _HAVE_CREDS, reason="OOTI_EMAIL/OOTI_PASSWORD not set")


@pytest.fixture(scope="module")
def ooti() -> Ooti:
    base_url = os.environ.get("OOTI_BASE_URL", DEFAULT_BASE_URL)
    return Ooti(base_url=base_url).connect()


@skip_without_creds
def test_connect_discovers_org(ooti: Ooti) -> None:
    assert ooti.org_pk is not None
    assert isinstance(ooti.teams, list)


@skip_without_creds
def test_list_clients(ooti: Ooti) -> None:
    response = clients_list.sync_detailed(org_pk=ooti.org_pk, client=ooti.client)
    assert response.status_code == 200


@skip_without_creds
def test_list_projects(ooti: Ooti) -> None:
    response = projects_list.sync_detailed(org_pk=ooti.org_pk, client=ooti.client)
    assert response.status_code == 200
