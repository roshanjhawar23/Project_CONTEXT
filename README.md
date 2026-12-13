# Project_CONTEXT

**An operational context engine for industrial safety.** It stores machines, sensors, people, permits, maintenance and incidents together, then applies rules across them so an incident is explained by what else was happening in the zone, not looked at in isolation.

[![CI](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml/badge.svg)](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-009688)
![React](https://img.shields.io/badge/React-TypeScript-61dafb)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)

![Operational overview](docs/images/dashboard.png)

## The idea

A normal alarm says "boiler pressure high". An operator then has to work out who is nearby, whether a work permit is active, and when the machine was last serviced, across separate systems. Project_CONTEXT keeps those facts in one model and runs rules over them. The headline rule: **a hot-work permit is active in a zone while equipment in that zone reads outside its limits.**

## Try it in two minutes

```bash
git clone https://github.com/roshanjhawar23/Project_CONTEXT.git
cd Project_CONTEXT
docker compose up --build        # PostgreSQL + Neo4j + API, loads the demo scenario
cd frontend && npm install && npm run dev
```

Open <http://localhost:5173>. The API docs are at <http://localhost:8000/docs>.

The demo scenario is a small plant with four zones. In the **Boiler Section** a hot-work permit is active while the boiler's temperature and pressure read above their limits and its safety-valve inspection is overdue. An open incident (a steam leak) is recorded in that zone. Open **Incidents → INC-1** to see how the rules connect those facts.

## What you can do

| Page | What it shows |
|---|---|
| **Dashboard** | Counts, per-zone health, the most severe findings and recent incidents, all computed from the stored data. |
| **Incidents → investigation** | An incident with the context around it: rule findings with their evidence, equipment readings against limits, permits, people in the zone and a timeline. |
| **Zones** | Status and safety score per zone, with the findings behind them. |
| **Machines** | Status, sensor readings against limits, health score and service dates. |
| **Context Explorer** | Pick a zone to see its people, permits, incidents and findings. |
| **Knowledge Graph** | Incidents, permits, people, zones, machines and sensors as a navigable graph. |

![Incident investigation](docs/images/investigation.png)

![Zone safety](docs/images/zones.png)

## How the rules work

`backend/app/services/risk_service.py` evaluates each zone and returns findings with evidence:

| Rule | Fires when |
|---|---|
| Reading over limit | A sensor reads above the limit for its machine type. |
| Active permit in risky zone | An approved, unexpired permit exists in a high or critical risk zone. |
| Maintenance overdue / service overdue | A pending task or a service date has passed. |
| Sensor unavailable | A sensor is offline or faulty, so the machine's state is unknown. |
| **Hot work near abnormal equipment** | A hot-work permit is active in a zone where a sensor is over its limit. Critical. |

A zone's status comes from its most severe finding. The sensor limits are demo values in `SENSOR_LIMITS`; a real deployment would load them from equipment specifications.

## Architecture

```mermaid
flowchart LR
  F[CSV files<br/>fusion pipeline] --> PG[(PostgreSQL)]
  F --> N4[(Neo4j)]
  SEED[Demo seed] --> PG
  PG --> RULES[Rule engine<br/>risk_service]
  RULES --> API[FastAPI /api/v1]
  PG --> API
  API --> UI[React + TypeScript UI]
```

## API

More than 50 endpoints under `/api/v1`, with interactive docs at `/docs`. The main groups:

- `GET /dashboard/`, `/zones/`, `/machines/`: computed views.
- `GET /incidents/`, `/incidents/{id}/investigation`, plus `POST`, `PUT`, `DELETE` for incidents.
- `GET /permits/` with create, update and delete (validated; duplicate numbers rejected).
- `GET /context/{worker|machine|zone}/{id}`, `/context/graph`.
- `/data-fusion/*`: CSV import pipeline for PostgreSQL and Neo4j.

## Not built yet

- Live CCTV and SCADA ingestion. Data currently arrives through the seed script and CSV imports.
- Excel and TXT import adapters (the files exist but are empty).
- Model-based (machine-learning) reasoning. Findings come from explicit rules.
- Authentication and role-based access.

## Run without Docker

You need Python 3.11+, Node 20+, PostgreSQL and Neo4j.

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # set your PostgreSQL and Neo4j credentials
python -m backend.app.seed                            # load the demo scenario
python -m uvicorn backend.app.main:app --reload
```

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -q tests
```

The tests need no running database. They run the API against an in-memory SQLite database seeded with the demo scenario and cover every read endpoint, incident and permit create/update/delete with validation, the dashboard and the rule engine. CI also builds the frontend, starts the full Docker stack and checks the API against real PostgreSQL on every push.

## Project layout

```text
backend/app/
  api/          FastAPI routers and request schemas
  models/       SQLAlchemy entities
  repositories/ database access
  services/     risk_service (rules), investigation, graph, context
  core/data_fusion/   CSV adapters, mapping, validation, loaders
  seed.py       demo scenario
alembic/        database migrations
frontend/src/   React + TypeScript UI
tests/          pytest suite
```

## License

MIT. See [LICENSE](LICENSE).
