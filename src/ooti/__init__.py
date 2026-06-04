"""OOTI Python SDK.

The public entry point is :class:`Ooti`. The generated client (models and
per-operation ``api`` functions) lives under :mod:`ooti._client` and is
imported lazily by users as needed, e.g.::

    from ooti import Ooti
    from ooti._client.api.clients import clients_list

    ooti = Ooti("me@example.com", "secret").connect()
    clients = clients_list.sync(org_pk=ooti.org_pk, client=ooti.client)
"""

from __future__ import annotations

from ._client import AuthenticatedClient, Client
from ._facade import DEFAULT_BASE_URL, Ooti
from .errors import AuthenticationError, NotConnectedError, OotiError

__version__ = "2.0.0"

__all__ = [
    "Ooti",
    "AuthenticatedClient",
    "Client",
    "OotiError",
    "AuthenticationError",
    "NotConnectedError",
    "DEFAULT_BASE_URL",
    "__version__",
]
