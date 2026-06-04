# Changelog

## 2.0.0

A complete rewrite. The SDK is now **generated from the OOTI client schema**
(`spec/openapi-client.yaml`) and wrapped in a small hand-written facade.

### Breaking changes

- **Import path.** Use `from ooti import Ooti` (was `from resources import ooti`).
- **Entry point.** `Ooti(email, password).connect()` returns a connected session;
  call generated `api` functions with `client=ooti.client`.
- **Base URL.** Now `https://api.ooti.co` (was `https://app.ooti.co/api/`).
  Endpoint paths include the `/api/v1/...` prefix.
- **Authentication.** `token-auth` now returns `access` + `refresh` (was `token`).
  The SDK sends `Authorization: JWT <access>` and refreshes automatically on 401.
  CSRF scraping has been removed.
- **API surface.** The SDK now mirrors the curated client schema (~17 resource
  groups). Modules that were not part of the supported client schema have been
  **removed**. See `docs/adr/0001-sdk-mirrors-client-schema.md`.
- **Return types.** Generated endpoints return typed `attrs` models / `Response`
  objects instead of untyped `{"status", "data"}` dicts.

### Added

- API-token authentication (`X-API-Token`) for integration endpoints.
- A `scripts/generate.py` to regenerate the client from the spec. During
  generation it relaxes the schema (drops `required`, marks properties
  `nullable`) so the generated `from_dict` parsers tolerate the `null`/missing
  fields the live API returns for nominally-required values, instead of raising
  `TypeError`. It also tidies the generated module names — the redundant `list/`
  URL segment is dropped (`clients_list_list` -> `clients_list`,
  `clients_list_create` -> `clients_create`) and `_2`-deduped siblings are
  resolved by their path parameters (e.g. `projects_list` vs
  `projects_list_by_team`). The committed spec stays faithful to what the API
  publishes.
- An example CLI under `examples/cli/` (Typer), runnable via `uv run ooti-cli`.

### Tooling

- Migrated to **uv** (Python 3.11+), **Ruff**, **mypy**, and **GitHub Actions**
  (replacing Pipenv, flake8/black/isort, and Travis CI).
