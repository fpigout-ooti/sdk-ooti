"""Step 5 - Revenue: create an invoice and list invoices.

Legacy equivalent: ``my_account.Invoices.create_invoice(...)`` /
``get_invoices_list()``. Banks, styleguides and invoice import/export from the
legacy walkthrough are not part of the curated client schema and are omitted.
"""

from __future__ import annotations

from _session import api_date, connect, first_id, show

from ooti._client.api.clients import clients_list
from ooti._client.api.invoices import invoices_create, invoices_list
from ooti._client.api.projects import projects_list
from ooti._client.models import InvoiceCreateRequest

ooti = connect()

# Pick an existing project and client to invoice against (created in step 3).
projects_resp = projects_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=1)
project_id = first_id(projects_resp)
clients_resp = clients_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=1)
client_id = first_id(clients_resp)

invoice = InvoiceCreateRequest(
    project=project_id,
    client=client_id,
    invoice_date=api_date(),
    references="Demo invoice",
    is_sent=False,
)
show("Create invoice", invoices_create.sync_detailed(ooti.org_pk, client=ooti.client, body=invoice))

show("List invoices", invoices_list.sync_detailed(ooti.org_pk, client=ooti.client, page_size=5))
