"""Step 2 - Teams: add a collaborator and list the organization's users.

Legacy equivalent: ``my_account.Orgusers.create_orguser(...)`` /
``my_account.Orgusers.get_orgusers_list()``.
"""

from __future__ import annotations

from _session import connect, show

from ooti._client.api.orgusers import orgusers_create, orgusers_list_retrieve
from ooti._client.models import OrgUserInputRequest

ooti = connect()

new_user = OrgUserInputRequest(
    first_name="Julien",
    last_name="Dupuis",
    email="julien+demo@ooti.co",
)
show(
    "Create org user", orgusers_create.sync_detailed(ooti.org_pk, client=ooti.client, body=new_user)
)

show("List org users", orgusers_list_retrieve.sync_detailed(ooti.org_pk, client=ooti.client))
