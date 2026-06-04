<!-- PROJECT LOGO -->
<br />
<p align="center">
  <a href="https://github.com/axonepro/sdk-ooti/blob/master/README.md">
    <img src="static/logo.png" alt="Logo" width="240" height="140">
  </a>

  <h3 align="center">SDK OOTI — Contributing</h3>

  <p align="center">
    <a href="https://api.ooti.co/api/v1/docs/">API docs</a>
    ·
    <a href="https://ooti.co/">ooti.co</a>
  </p>
</p>

## About

`ooti-api` is generated from the OOTI client schema (`spec/openapi-client.yaml`)
with `openapi-python-client`, wrapped in a hand-written facade (`src/ooti/`).

## Prerequisites

- Python **3.11+**
- [uv](https://docs.astral.sh/uv/)

## Getting started

```sh
uv sync                 # create the environment and install all deps
uv run pre-commit install
```

For live smoke tests, set credentials in your environment (or a local `.env`):

```sh
OOTI_EMAIL=you@example.com
OOTI_PASSWORD=yourpassword
OOTI_BASE_URL=https://api.ooti.co   # optional
```

## Tests

```sh
uv run pytest tests -m "not integration"        # mocked unit tests (default)
uv run --package ooti-cli pytest examples/cli/tests   # example CLI tests
uv run pytest tests -m integration              # live smoke tests (needs creds)
```

## Lint, format, types

```sh
uv run ruff check .
uv run ruff format .
uv run mypy src/ooti
```

## Regenerating the client

Never hand-edit `src/ooti/_client/`. Change the spec and regenerate:

```sh
# edit spec/openapi-client.yaml
uv run python scripts/generate.py
```

Commit the regenerated `src/ooti/_client/` along with the spec change.

## Conventions

- Ruff enforces formatting and lint (line length 100). Run it before pushing.
- Public, hand-written code lives in `src/ooti/` and must pass `mypy --strict`.
- Branch names: `feat+xxx`, `fix+xxx`, `chore+xxx`. Use informative commit messages.

## Releasing

Releases are published to PyPI via GitHub Actions on a version tag using
**Trusted Publishing** (OIDC) — no stored tokens.

```sh
# bump version in pyproject.toml and src/ooti/__init__.py, update CHANGELOG.md
git tag v2.0.0
git push origin v2.0.0   # triggers .github/workflows/release.yml
```

<!-- LICENSE -->
## License

MIT. Copyright (C) 2016-2026 AxonePro S.A.S. info@ooti.co
