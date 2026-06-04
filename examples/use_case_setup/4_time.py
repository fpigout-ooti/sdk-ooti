"""Step 4 - Time: log hours for a team and list worklogs.

Legacy equivalent: ``my_account.Timelogs.create_timelogs_hourslogs_my_list(...)``
/ ``get_timelogs_*``. Worklog operations are keyed by ``team_pk``.
"""

from __future__ import annotations

from _session import api_date, connect, show, team_pk

from ooti._client.api.timelogs import timelogs_worklogs_create, timelogs_worklogs_list
from ooti._client.models import WorklogInputRequest

ooti = connect()
team = team_pk(ooti)

worklog = WorklogInputRequest(hours=8.0, date=api_date(), description="Demo worklog")
show(
    "Create worklog",
    timelogs_worklogs_create.sync_detailed(team, client=ooti.client, body=worklog),
)

show(
    "List worklogs",
    timelogs_worklogs_list.sync_detailed(team, client=ooti.client, page_size=5),
)
