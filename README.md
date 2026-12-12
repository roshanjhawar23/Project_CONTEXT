#  PROJECT_CONTEXT

## Turning Industrial Data Into Real-Time Safety Decisions

### AI-Powered Industrial Safety Intelligence Platform


PROJECT_CONTEXT is an AI-driven operational intelligence platform that understands relationships between industrial assets, workers, sensors, permits, and maintenance data to detect risks, explain incidents, and recommend actions.

Unlike traditional monitoring systems that only generate alerts, PROJECT_CONTEXT understands **why an incident happens** and provides an explainable response.

---

## Project status

[![CI](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml/badge.svg)](https://github.com/roshanjhawar23/Project_CONTEXT/actions/workflows/ci.yml)

**Implemented**

- FastAPI backend (`/api/v1`) with health, data-fusion, permits, incidents, context, reasoning, decision, attention and dashboard routes.
- PostgreSQL data model (machines, workers, zones, sensors, permits, maintenance, shifts, incidents, alerts) with Alembic migrations.
- Data-fusion pipeline: CSV, Excel and TXT adapters, schema mapping, validation and de-duplication, with loaders for PostgreSQL and Neo4j.
- Knowledge-graph ontology and sample Cypher; React + TypeScript operator dashboard.
- Sensor data from the public NASA turbofan dataset (FD001 sample included in `datasets/`; see `datasets/README.md` for the rest).
- Automated tests and CI (`pytest -q tests`).

**Not yet built**

- Live CCTV and SCADA ingestion. These are planned; today the sources are file imports.
- Model-based reasoning. The reasoning and decision routes currently return aggregated operational context for the dashboard; the explanation examples below describe the target behaviour.

---

#  The Problem

Modern industrial plants generate enormous amounts of operational data:

- IoT sensor streams
- Machine health data
- Worker activity
- Safety permits
- Maintenance records
- Incident reports

However, this information exists in disconnected systems.

Traditional systems answer:

> "What happened?"

Example:

```
Temperature exceeded 96°C
```

But operators need to know:

```
Why did this happen?

Who is affected?

What conditions caused this?

What action should be taken?
```

This lack of operational context leads to:

- Delayed decision-making
- Safety risks
- Equipment failures
- Human dependency
- Inefficient incident investigation


#  Our Solution

PROJECT_CONTEXT introduces an **Operational Context Engine** that connects industrial data sources and converts raw events into actionable intelligence.


The platform follows:

```
Industrial Data

      ↓

Context Understanding

      ↓

Knowledge Graph

      ↓

AI Reasoning

      ↓

Decision Recommendation
```


The system moves industrial safety from:

```
Reactive Monitoring
```

to:

```
Predictive Operational Intelligence
```


#  Why PROJECT_CONTEXT Is Different

## Traditional Systems

A traditional alarm system says:

```
Boiler Temperature High
```

## PROJECT_CONTEXT

Our AI explains:

```
Boiler-02 temperature exceeded safe limits

because:

✓ Worker W104 entered Zone B
✓ Work permit was expired
✓ Preventive maintenance was overdue
✓ Sensor readings showed abnormal behaviour

Recommended Action:

✓ Shutdown Boiler-02
✓ Notify supervisor
✓ Dispatch safety team
✓ Verify worker evacuation
```

The focus is not only detection.

The focus is:

## Understanding Context + Explaining Decisions


#  System Architecture


```
                Industrial Data Sources

        Sensors      Machines      Workers
            |            |            |
            |            |            |
            ---------------------------
                         |
                         ↓

              Data Fusion Layer

                         |
                         ↓

          Operational Context Engine

                         |
                         ↓

              Knowledge Graph

                         |
                         ↓

             AI Reasoning Engine

                         |
                         ↓

              Decision Engine

                         |
                         ↓

             Operator Dashboard
```


#  Core Intelligence Modules

## 1. Operational Context Engine

The core layer responsible for understanding relationships between events.

It combines:

- Machine status
- Sensor values
- Worker location
- Permit conditions
- Maintenance history

Example:

```
Worker + Permit + Machine + Sensor
                ↓
          Operational Context
```

#  2. Knowledge Graph Engine


PROJECT_CONTEXT represents industrial entities and their relationships using a knowledge graph.

Example:

```
Worker W104

     |
Entered

     ↓

Zone B

     |
Near

     ↓

Boiler-02

     |
High Temperature

     ↓

Incident INC-1024
```

The Knowledge Graph enables:

- Relationship discovery
- Root cause analysis
- Incident reconstruction
- Context-based reasoning

#  3. AI Reasoning Engine


The AI reasoning layer analyzes multiple evidence sources and generates explainable conclusions.

Example:

```
Risk Level: CRITICAL

AI Confidence: 96%

Evidence:

✓ Temperature exceeded threshold
✓ Permit validation failed
✓ Worker inside hazardous area
✓ Maintenance overdue
```

The system avoids black-box decisions by showing:

- Evidence
- Reasoning
- Confidence
- Recommended actions


#  4. Decision Engine

The decision engine converts AI insights into operational actions.

Example:

```
AI Recommendation:

1. Shutdown Boiler-02

2. Notify Shift Supervisor

3. Dispatch Safety Team

4. Verify Worker Evacuation

5. Schedule Emergency Maintenance
```

#  Key Features

##  Operational Dashboard

Provides real-time visibility of:

- Machine health
- Worker activity
- Active incidents
- AI confidence
- System status
- Operational metrics


##  AI Incident Investigation

Automatically reconstructs incidents using:

- Evidence collection
- Context analysis
- Timeline reconstruction
- Risk evaluation
- AI explanation

## Interactive Knowledge Graph


Visualizes relationships between:

- Machines
- Workers
- Sensors
- Permits
- Maintenance
- Incidents


##  Explainable AI

Every decision contains:

- Reason
- Evidence
- Confidence score
- Recommended response

# Application Screenshots

## Operational Dashboard

(Add screenshot here)


---

## Knowledge Graph Explorer

(Add screenshot here)


---

## Incident Investigation

(Add screenshot here)


---

# 🛠️ Technology Stack


## Frontend

| Technology | Purpose |
|---|---|
| React.js | User Interface |
| TypeScript | Type Safety |
| Tailwind CSS | Modern Styling |
| React Flow | Knowledge Graph Visualization |
| Recharts | Data Visualization |
| React Router | Application Routing |
| Axios | API Communication |


## Backend

| Technology | Purpose |
|---|---|
| FastAPI | Backend API |
| Python | Core Logic |
| PostgreSQL | Database |
| Neo4j | Knowledge Graph |
| SQLAlchemy | Database ORM |
| Pydantic | Data Validation |


---

# 📂 Project Structure
```
PROJECT_CONTEXT

│
├── backend
│
│   ├── app
│   │
│   ├── core
│   │   ├── context_engine
│   │   ├── reasoning_engine
│   │   ├── attention_engine
│   │   └── decision_engine
│   │
│   ├── database
│   │
│   └── knowledge_graph
│
│
├── frontend
│
│   ├── src
│   │
│   ├── components
│   │
│   ├── pages
│   │
│   ├── services
│   │
│   └── hooks
│
│
└── README.md
```

# ⚙️ Installation

## Backend

Clone repository:

```bash
git clone <repository-url>

cd PROJECT_CONTEXT/backend
```


Create environment:

```bash
python -m venv .venv
```


Activate:

Windows:

```bash
.venv\Scripts\activate
```


Install dependencies:

```bash
pip install -r requirements.txt
```


Run server:

```bash
python -m uvicorn backend.app.main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```


---

## Frontend

Navigate:

```bash
cd frontend
```

Install packages:

```bash
npm install
```

Run:

```bash
npm run dev
```

Frontend:

```
http://localhost:5173
```

# 🔄 Demo Workflow

```
1. Open Operational Dashboard

          ↓

2. Detect abnormal machine condition

          ↓

3. AI correlates:
   - Sensor data
   - Worker presence
   - Permit status
   - Maintenance history

          ↓

4. Knowledge Graph reveals relationships

          ↓

5. AI explains incident

          ↓

6. Decision Engine recommends action
```

#  Future Scope

## Industrial Integration

- SCADA integration
- Real-time IoT streaming
- Industrial protocols

## Advanced AI

- Predictive maintenance
- Computer vision safety monitoring
- Digital twin integration

## Enterprise Deployment

- Multi-plant monitoring
- Cloud deployment
- Large-scale industrial intelligence


# 🏆 Vision


PROJECT_CONTEXT aims to create safer industries by transforming disconnected operational data into explainable intelligence.


The future of industrial safety is not more alarms.

It is:

# Context-Aware AI Decision Making

---

## Built For

AI + Industrial Automation + Safety Intelligence