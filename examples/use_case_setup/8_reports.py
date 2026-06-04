"""Step 8 - Reports: read organization analytics.

The legacy walkthrough created and generated PDF reports via
``my_account.Reports.*``. The curated client schema does not expose the reports
module, so this step instead reads the organization-level metrics and periods,
which are the closest reporting/analytics endpoints available.
"""

from __future__ import annotations

from _session import connect, show

from ooti._client.api.organizations import (
    organizations_metrics_retrieve,
    organizations_periods_retrieve,
)

ooti = connect()

show(
    "Organization metrics",
    organizations_metrics_retrieve.sync_detailed(ooti.org_pk, client=ooti.client),
)

show("Organization periods", organizations_periods_retrieve.sync_detailed(client=ooti.client))
