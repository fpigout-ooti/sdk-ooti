<p align="center">
  <img src="static/logo.png" alt="OOTI" height="64" />
  <h3 align="center">OOTI Python SDK</h3>
  <p align="center">
    A Python client for the <a href="https://ooti.co/">OOTI</a> API.
  </p>
</p>

---

`ooti-api` 2.0 is generated from the OOTI **client schema** (`spec/openapi-client.yaml`)
with [`openapi-python-client`](https://github.com/openapi-generators/openapi-python-client),
and wrapped in a small hand-written **facade** that handles login, token refresh,
and organization discovery.

> **Upgrading from 1.x?** 2.0 is a breaking rewrite. See [CHANGELOG.md](CHANGELOG.md).

## Requirements

- Python **3.11+**

## Installation

```sh
pip install ooti-api
```

## Quick start

```python
from ooti import Ooti
from ooti._client.api.clients import clients_list

# Log in (or set OOTI_EMAIL / OOTI_PASSWORD in the environment)
ooti = Ooti("you@example.com", "password").connect()

print(ooti.org_pk, ooti.teams)

# Call any generated endpoint with the authenticated client
response = clients_list.sync_detailed(org_pk=ooti.org_pk, client=ooti.client)
print(response.status_code)
```

### Authentication

- **JWT (interactive):** pass `email` / `password`. `connect()` obtains `access`
  and `refresh` tokens, sends `Authorization: JWT <access>`, and refreshes
  automatically on a 401.
- **API token (integrations):** pass `api_token=...`; requests are sent with the
  `X-API-Token` header.

```python
# Integration platforms (Make, Zapier, n8n)
ooti = Ooti(api_token="your-api-token").connect()
```

### Targeting another environment

```python
ooti = Ooti("you@example.com", "password", base_url="https://api.ooti.co").connect()
```

## How it is structured

| Path | Role |
|------|------|
| `src/ooti/` | The facade (`Ooti`), errors, and auth flow — the stable public API |
| `src/ooti/_client/` | **Generated** code (models + per-operation `api` functions). Never hand-edited. |
| `spec/openapi-client.yaml` | The OpenAPI client schema — the source of truth |
| `examples/cli/` | A small Typer CLI built on the SDK (uv workspace member) |

The generated `api` functions and `models` are imported directly, e.g.
`from ooti._client.api.projects import projects_list` and
`from ooti._client.models import ClientInputRequest`.

## Development

This project uses [uv](https://docs.astral.sh/uv/).

```sh
uv sync                 # create the environment
uv run pytest tests -m "not integration"   # unit tests (mocked, no network)
uv run ruff check .     # lint
uv run ruff format .    # format
uv run mypy src/ooti    # type-check the facade
```

### Regenerating the client

Edit `spec/openapi-client.yaml`, then:

```sh
uv run python scripts/generate.py
```

This rewrites `src/ooti/_client/` from the spec. Generated code is committed.

### Live smoke tests

Opt-in tests hit a real environment and are skipped unless credentials are set:

```sh
OOTI_EMAIL=… OOTI_PASSWORD=… OOTI_BASE_URL=https://api.ooti.co \
  uv run pytest tests -m integration
```

## License

MIT.
