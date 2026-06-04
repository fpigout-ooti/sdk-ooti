"""Step 7 - Opportunities: create a contact and a prospective project (opportunity).

Legacy equivalent: ``my_account.Contacts.create_contact`` plus creating a project
in a pipeline ``stage``. Pipeline/stage listing endpoints are not part of the
curated client schema, so the opportunity is created as a normal project here.
"""

from __future__ import annotations

from _session import connect, show

from ooti._client.api.contacts import contacts_create, contacts_list
from ooti._client.api.projects import projects_create
from ooti._client.models import (
    ContactOutputSerializerListRequest,
    ProjectInputRequest,
    ProjectInputRequestCountry,
    ProjectInputRequestLanguage,
)

ooti = connect()

# Contact
contact = ContactOutputSerializerListRequest(name="Contact test", tags=[])
show("Create contact", contacts_create.sync_detailed(ooti.org_pk, client=ooti.client, body=contact))
show("List contacts", contacts_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=5))

# Opportunity (a project with a low win probability)
opportunity = ProjectInputRequest(
    project_title="Opportunity test",
    country=ProjectInputRequestCountry.FR,
    language=ProjectInputRequestLanguage.FR,
    probability=20,
)
show(
    "Create opportunity",
    projects_create.sync_detailed(ooti.org_pk, client=ooti.client, body=opportunity),
)
