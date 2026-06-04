# ooti-cli (example)

A [Typer](https://typer.tiangolo.com/) command-line app that exposes **every**
generated OOTI SDK operation. Commands are registered by introspecting
`ooti._client.api`: each operation becomes a command under its resource group,
with the operation's path parameters as arguments, query parameters as options,
and the request-body model passed as JSON via `--data`. It is a uv **workspace
member** of the SDK repo, so it always runs against the local SDK.

## Setup

From the repository root:

```sh
uv sync
```

Create a `.env` (or export the variables):

```sh
OOTI_EMAIL=you@example.com
OOTI_PASSWORD=secret
# optional, defaults to https://api.ooti.co
OOTI_BASE_URL=https://api.ooti.co
```

## Usage

Explore the full surface with `--help` at each level:

```sh
uv run ooti-cli --help              # list resource groups + login
uv run ooti-cli clients --help      # list every clients operation
uv run ooti-cli clients list --help
```

Examples:

```sh
uv run ooti-cli login

# GET with path + query params
uv run ooti-cli clients list 123 --page 1 --page-size 50
uv run ooti-cli clients get 456

# POST with a JSON body parsed into the operation's request model
uv run ooti-cli clients create 123 \
  --data '{"name": "Acme", "billing_address": "1 Main St"}'

uv run ooti-cli phases toggle-create --data '{"type": "project", "obj_id": 1}'
```

Command names are derived from the generated module names (e.g. `clients_list`,
`clients_create`), then shortened to a concise verb: `list`, `create`, `get`
(retrieve), `update` (PATCH), `replace` (PUT), and `delete` (destroy). Endpoints
that share a base name are disambiguated by their path parameters, e.g.
`projects list` vs `projects list-by-team`. Each command reuses the generated
request builder but prints the raw JSON response, so it works against real
payloads that the generated response models would reject (for example a
nominally required nested field returned as `null`).

## Tests

```sh
uv run --package ooti-cli pytest examples/cli/tests
```

Tests mock all HTTP with `respx`, so no network or credentials are needed.
