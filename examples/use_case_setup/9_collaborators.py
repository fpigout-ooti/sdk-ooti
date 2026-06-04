"""Step 9 - Collaborators: invite an existing org user to a team.

Legacy equivalent: ``my_account.Orgusers.invite_orguser(orguser_pk, team_pk)``.
"""

from __future__ import annotations

from _session import connect, first_id, show, team_pk

from ooti._client.api.orgusers import (
    orgusers_all_list,
    orgusers_invite_create,
    orgusers_list_retrieve,
)
from ooti._client.models import OrgUserInviteRequest

ooti = connect()
team = team_pk(ooti)

# Pick an existing org user to invite (the connected user's pk if known,
# otherwise the first one in the directory).
people = orgusers_all_list.sync_detailed(client=ooti.client, page_size=1)
orguser_id = ooti.orguser_pk or first_id(people)

if orguser_id is None:
    print("No org user available to invite; create one first (see 2_teams.py).")
else:
    invite = OrgUserInviteRequest(orguser=orguser_id, team=team)
    invite_resp = orgusers_invite_create.sync_detailed(client=ooti.client, body=invite)
    show("Invite collaborator", invite_resp)

show("List org users", orgusers_list_retrieve.sync_detailed(ooti.org_pk, client=ooti.client))
