"""Step 1 - Interface: update organization-level settings.

Legacy equivalent: ``my_account.Organizations.update_organization_details(...)``.
"""

from __future__ import annotations

from _session import connect, show

from ooti._client.api.organizations import organizations_partial_update, organizations_retrieve
from ooti._client.models import PatchedOrganizationInputRequest

ooti = connect()

show("Current organization", organizations_retrieve.sync_detailed(ooti.org_pk, client=ooti.client))

update = PatchedOrganizationInputRequest(name="OOTI demo organization")
show(
    "Update organization",
    organizations_partial_update.sync_detailed(ooti.org_pk, client=ooti.client, body=update),
)
