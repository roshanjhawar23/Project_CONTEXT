# Project_CONTEXT

**An operational context engine for industrial safety.** It pulls machine, sensor, worker, permit, maintenance and shift data into one model so an incident can be examined with its surrounding context, not as an isolated alarm.

[![CI](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml/badge.svg)](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.11+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.139-009688)
![React](https://img.shields.io/badge/React-TypeScript-61dafb)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791)
![Neo4j](https://img.shields.io/badge/Neo4j-graph-008CC1)

## The idea

A traditional alarm says "Boiler-02 temperature high". An operator then has to work out who was nearby, whether the work permit was valid and when the machine was last serviced, across separate systems. Project_CONTEXT stores those facts together and links them, so the answer to "why did this happen and who is affected" is one query away.

## Architecture

```mermaid
flowchart LR
  F[CSV files<br/>sensors, permits, maintenance, shifts] --> A[Data-fusion pipeline<br/>adapters · schema mapper · validators · de-duplication]
  A --> PG[(PostgreSQL<br/>entities and records)]
  A --> N4[(Neo4j<br/>relationship graph)]
  PG --> API[FastAPI service<br/>/api/v1]
  N4 --> API
  API --> UI[React + TypeScript dashboard]
```

## What is implemented

| Area | Details |
|---|---|
| **API** | FastAPI service with 41 endpoints under `/api/v1`: health, database, data-fusion, dashboard, context, incidents, permits, attention, reasoning and decision. |
| **Data model** | PostgreSQL entities for machines, workers, zones, sensors, permits, maintenance, shifts, incidents and alerts, with Alembic migrations, repositories and services. |
| **Data fusion** | CSV adapter, schema mapper, validators and de-duplication, with loaders for PostgreSQL and Neo4j. |
| **Dashboard** | React + TypeScript pages for the dashboard, machines, zones, incidents, incident investigation, context explorer and knowledge graph. |
| **Sample data** | Public NASA turbofan engine dataset in `datasets/raw/nasa_turbofan` for sensor-style data. |
| **Containers** | Dockerfile and Docker Compose for PostgreSQL, Neo4j and the backend. CI starts the whole stack and calls the API on every push. |
| **Quality** | pytest suite and GitHub Actions CI. |

## Not built yet

- Live CCTV and SCADA ingestion. Data currently arrives through file imports.
- Excel and TXT import adapters (the files exist but are empty).
- Model-based reasoning. The reasoning and decision endpoints currently return aggregated operational context for the dashboard; they do not yet run a model.
- Authentication and role-based access.

## Quick start with Docker

```bash
git clone https://github.com/roshanjhawar23/Project_CONTEXT.git
cd Project_CONTEXT
docker compose up --build
```

This starts PostgreSQL, Neo4j and the backend. The API is at <http://localhost:8000> (docs at `/docs`) and the Neo4j browser at <http://localhost:7474>. The default passwords are for local use only; set `POSTGRES_PASSWORD` and `NEO4J_PASSWORD` in a `.env` file to change them. Tables are created when the backend starts. Start the dashboard with `cd frontend && npm install && npm run dev`.

## Quick start without Docker

You need Python 3.11+, Node 20+, a PostgreSQL database and a Neo4j instance.

```bash
git clone https://github.com/roshanjhawar23/Project_CONTEXT.git
cd Project_CONTEXT

# Backend (run from the repository root)
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # then set your PostgreSQL and Neo4j credentials
alembic upgrade head
python -m uvicorn backend.app.main:app --reload
```

The API runs at <http://127.0.0.1:8000> with interactive docs at `/docs`.

```bash
# Frontend
cd frontend
npm install
npm run dev                        # http://localhost:5173
```

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -q tests
```

The tests need no running database: they check that the API starts, the health routes respond, and the dashboard context aggregates correctly on an empty in-memory database.

## Project layout

```text
backend/app/
  api/          FastAPI routers
  models/       SQLAlchemy entities
  repositories/ database access
  services/     business logic and context building
  core/data_fusion/   adapters, mapping, validation, loaders
  db/           PostgreSQL and Neo4j connections
alembic/        database migrations
frontend/src/   React + TypeScript dashboard
tests/          pytest suite
datasets/       NASA turbofan sample data
```

## Roadmap

1. Real knowledge-graph queries behind the context and investigation endpoints.
2. Excel/TXT adapters and a seed script for demo data.
3. Authentication, then model-assisted incident explanation.

## License

MIT. See [LICENSE](LICENSE).
