"""Step 6 - Costs: register a contractor, an expense and a subcontractor job invoice.

Legacy equivalent: ``my_account.Contracts.create_contractors`` /
``Jobs.create_jobs_invoice`` plus expense creation. Employee salary contracts
from the legacy walkthrough are not exposed by the curated client schema.
"""

from __future__ import annotations

from _session import api_date, connect, created_id, first_id, show, team_pk

from ooti._client.api.contracts import contracts_contractor_create, contracts_contractor_list
from ooti._client.api.expenses import expenses_create, expenses_groups_create, expenses_groups_list
from ooti._client.api.jobs import jobs_invoices_create
from ooti._client.models import (
    ContractorInputRequest,
    ExpenseGroupInputRequest,
    ExpenseInputRequest,
    JobInvoiceInputRequest,
)

ooti = connect()
team = team_pk(ooti)

# Contractor
contractor_resp = contracts_contractor_create.sync_detailed(
    ooti.org_pk,
    client=ooti.client,
    body=ContractorInputRequest(name="Contractor test"),
)
show("Create contractor", contractor_resp)
contractor_id = created_id(contractor_resp)
show("List contractors", contracts_contractor_list.sync_detailed(ooti.org_pk, client=ooti.client))

# Expense group (an expense must belong to one); reuse an existing one or create it.
groups_resp = expenses_groups_list.sync_detailed(team, client=ooti.client, page_size=1)
group_id = first_id(groups_resp)
if group_id is None:
    group_resp = expenses_groups_create.sync_detailed(
        team,
        client=ooti.client,
        body=ExpenseGroupInputRequest(team=team, orguser=ooti.orguser_pk, description="Demo group"),
    )
    show("Create expense group", group_resp)
    group_id = created_id(group_resp)

# Expense
show(
    "Create expense",
    expenses_create.sync_detailed(
        ooti.org_pk,
        client=ooti.client,
        body=ExpenseInputRequest(
            description="Taxi", amount=42.0, date=api_date(), expense_group=group_id
        ),
    ),
)

# Subcontractor job invoice
show(
    "Create job invoice",
    jobs_invoices_create.sync_detailed(
        ooti.org_pk,
        client=ooti.client,
        body=JobInvoiceInputRequest(contractor=contractor_id, team=team, date=api_date()),
    ),
)
