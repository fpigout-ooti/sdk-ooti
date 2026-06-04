"""Step 3 - Projects: client -> project -> fee project -> phase, then list.

Legacy equivalent: ``my_account.Clients.create_client`` / ``Projects.create_project``
/ ``Fees.create_fee_project`` / ``Phases.create_phase``.

Unlike the legacy script (which relied on hard-coded primary keys), this chains
the real ids returned by each create call.
"""

from __future__ import annotations

from _session import connect, created_id, show

from ooti._client.api.clients import clients_create, clients_list
from ooti._client.api.fees import fees_projects_create
from ooti._client.api.phases import phases_create, phases_list_retrieve
from ooti._client.api.projects import projects_create, projects_list
from ooti._client.models import (
    ClientInputRequest,
    FeeProjectInputRequest,
    ProjectInputRequest,
    ProjectInputRequestCountry,
    ProjectPhaseInputRequest,
)

ooti = connect()

# Client
client_resp = clients_create.sync_detailed(
    ooti.org_pk,
    client=ooti.client,
    body=ClientInputRequest(
        company_name="Client test",
        name="Client test",
        billing_address="1 Main Street",
        tags=[],
    ),
)
show("Create client", client_resp)
client_id = created_id(client_resp)

# Project (linked to the client we just created)
project_resp = projects_create.sync_detailed(
    ooti.org_pk,
    client=ooti.client,
    body=ProjectInputRequest(
        project_title="Project test",
        client=client_id,
        city="Paris",
        country=ProjectInputRequestCountry.FR,
    ),
)
show("Create project", project_resp)
project_id = created_id(project_resp)

# Fee project (phases reference a fee project)
fee_resp = fees_projects_create.sync_detailed(
    ooti.org_pk,
    client=ooti.client,
    body=FeeProjectInputRequest(title="Fee 1", project=project_id, fee_pct=10, cost=1000),
)
show("Create fee project", fee_resp)
fee_id = created_id(fee_resp)

# Phase (inside the project, attached to the fee project)
if project_id is not None:
    phase_resp = phases_create.sync_detailed(
        project_id,
        client=ooti.client,
        body=ProjectPhaseInputRequest(name="Phase 1", pct=100, fee_project=fee_id, dependants=[]),
    )
    show("Create phase", phase_resp)
    show("List phases", phases_list_retrieve.sync_detailed(project_id, client=ooti.client))

show("List clients", clients_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=5))
show("List projects", projects_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=5))
