# Automate Connector

## Overview

The `automate-connector` repository contains the vendor-specific integration responsible for extracting dealership data from the Automate DMS and preparing it for migration into Tekion ARC.

This connector owns its Automate-specific authentication, navigation, extraction workflows, data handling, transformation and migration behaviour.

It is maintained independently from the other DMS connectors because Automate has its own interface, extraction sequence and data structures.

## Responsibilities

- Connect to the authorized Automate DMS environment.
- Authenticate using the existing supported authentication mechanism.
- Navigate Automate-specific workflows.
- Extract supported dealership data.
- Handle vendor-specific extraction failures.
- Transform extracted data into the required ARC-compatible format.
- Preserve existing migration behaviour and data integrity.
- Report extraction and processing errors.

## Vendor Identity

| Property | Value |
|---|---|
| Vendor | AUTOMATE |
| Repository | automate-connector |
| Target platform | Tekion ARC |
| Connector type | Vendor-specific DMS connector |

## Architecture

The connector must maintain its own implementation of the vendor-specific extraction workflow.

Document the actual implementation here:

- Authentication mechanism: To be documented
- Navigation mechanism: To be documented
- Extraction workflow: To be documented
- Supported data entities: To be documented
- Transformation and mapping: To be documented
- Error-handling strategy: To be documented

## Vendor-Specific Workflow

Document the actual Automate extraction sequence here.

| Workflow | Extraction steps | Status |
|---|---|---|
| Customer data | To be documented | Pending |
| Vehicle data | To be documented | Pending |
| Deal data | To be documented | Pending |
| Service data | To be documented | Pending |

Do not assume that Automate workflow steps correspond to steps in another vendor connector.

## Repository Development Guidelines

1. Preserve existing extraction behaviour unless the requested change requires modifying it.
2. Avoid unrelated refactoring.
3. Maintain existing naming and architectural conventions.
4. Preserve backward compatibility where required.
5. Add or update tests for every affected behaviour.
6. Do not introduce changes to other vendor connectors.

## AI Migration Agent Integration

This repository is registered under the logical vendor identifier `AUTOMATE`.

When a Jira Story identifies `AUTOMATE`, the central repository registry must resolve it to this repository.

The AI Migration Agent may:

- Analyze relevant source files.
- Investigate Automate-specific workflow failures.
- Identify affected functions and dependencies.
- Prepare a targeted implementation plan.
- Modify relevant code in an isolated workspace.
- Run available deterministic tests.
- Produce a Git diff for validation.

The AI agent must not select another vendor repository or expand its scope beyond this connector.

## Testing and Validation

Before creating a pull request:

- Run relevant unit tests.
- Run relevant integration tests where available.
- Run existing lint and type-check commands where configured.
- Inspect the complete Git diff.
- Check for unrelated modifications.
- Verify that existing connector behaviour has not been unintentionally changed.

Actual commands must be documented after repository inspection.

## Security

- Never commit credentials, passwords, cookies or API tokens.
- Do not include dealership credentials in logs or Jira comments.
- Use approved secure credential handling.
- Preserve existing authorization and data-protection controls.

## Documentation Maintenance

Update this README when the actual extraction architecture, supported workflows, development commands or testing requirements change.

**Note:** This README documents the intended repository responsibilities. Actual implementation details must be verified against the source code.

## FastAPI Items Server

The repository includes a small FastAPI server in `src/automate_connector/api/`. It serves sample items from an in-memory store that is process-local and not persisted; restarting the server resets the data. The server does not call any vendor systems or the Reynolds client.

### Installation

Requires Python 3.10+ (the package metadata declares `>=3.10`; the Story targets 3.11+).

```bash
pip install -e ".[test]"
```

This installs FastAPI, Uvicorn, Pydantic and pytest from `pyproject.toml`.

### Starting the server

```bash
uvicorn automate_connector.api.main:app --reload
```

The API is then available at `http://127.0.0.1:8000`. Interactive docs are at `http://127.0.0.1:8000/docs`.

### API endpoints

| Method | Endpoint | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/` | Welcome message | 200 | — |
| GET | `/health` | Health status | 200 | — |
| GET | `/api/v1/items` | List sample items | 200 | — |
| GET | `/api/v1/items/{item_id}` | Get an item by integer ID | 200 | 404 if not found, 422 if ID is not an integer |
| POST | `/api/v1/items` | Create an item | 201 | 422 if the payload is invalid |

Request body for `POST /api/v1/items`:

| Field | Type | Rules |
|---|---|---|
| `name` | string | required, 1–200 characters |
| `description` | string or null | optional, max 1000 characters |
| `price` | number | required, `>= 0` |

Examples:

```bash
curl http://127.0.0.1:8000/
# {"message":"Welcome to the automate connector API"}

curl http://127.0.0.1:8000/health
# {"status":"ok"}

curl http://127.0.0.1:8000/api/v1/items
# {"items":[{"id":1,"name":"Sample widget","description":"A basic sample item","price":9.99}, ...],"count":2}

curl http://127.0.0.1:8000/api/v1/items/1
# {"id":1,"name":"Sample widget","description":"A basic sample item","price":9.99}

curl http://127.0.0.1:8000/api/v1/items/999
# {"detail":"Item 999 not found"}   (HTTP 404)

curl -X POST http://127.0.0.1:8000/api/v1/items \
  -H "Content-Type: application/json" \
  -d '{"name":"New item","description":"optional","price":5}'
# {"id":3,"name":"New item","description":"optional","price":5.0}   (HTTP 201)
```

### Running the tests

```bash
python -m pytest -q
```

The API tests live in `tests/test_api.py` and use FastAPI's `TestClient`.
