# Use-case setup walkthrough

A guided tour of a typical OOTI setup, rewritten for the **2.0 generated SDK**.
Each numbered script is standalone and focuses on one business area, calling the
generated `api` functions with typed request models and the authenticated
`Ooti` client.

| Step | Script | What it shows |
|------|--------|---------------|
| 1 | `1_interface.py` | Read and update organization-level settings |
| 2 | `2_teams.py` | Create a collaborator (org user) and list users |
| 3 | `3_projects.py` | Client → project → fee project → phase, then list |
| 4 | `4_time.py` | Log hours for a team and list worklogs |
| 5 | `5_revenue.py` | Create an invoice and list invoices |
| 6 | `6_costs.py` | Contractor, expense, and subcontractor job invoice |
| 7 | `7_opportunities.py` | Create a contact and a prospective project |
| 8 | `8_reports.py` | Read organization metrics and periods |
| 9 | `9_collaborators.py` | Invite an org user to a team |

## Running

Set credentials in the environment (or a local `.env`), then run any step from
this directory:

```sh
cd examples/use_case_setup
export OOTI_EMAIL=you@example.com OOTI_PASSWORD=secret
# optional: export OOTI_BASE_URL=https://api.ooti.co
uv run python 3_projects.py
```

The scripts derive `org_pk` and the team id from the connected session instead
of the hard-coded primary keys the legacy walkthrough relied on, and step 3
chains the real ids returned by each create call.

> **Heads up:** these scripts create real data in the connected organization.
> Point them at a test/staging account.

## Differences from the legacy walkthrough

The 2.0 SDK mirrors the curated OpenAPI client schema, which is smaller than the
legacy surface. A few legacy areas have no equivalent and are either omitted or
substituted:

- **Reports** (PDF generation) — not in the client schema; step 8 reads
  organization metrics/periods instead.
- **Banks, styleguides, invoice import/export** — omitted from step 5.
- **Employee salary contracts** — omitted from step 6.
- **Pipeline/stage listing** — omitted from step 7 (the opportunity is created
  as a normal project).
- **Roles, phase revisions, default phase sets, imports** — omitted.
