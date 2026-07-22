from __future__ import annotations

from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from backend.app.db.neo4j import get_driver
from backend.app.db.postgres import SessionLocal

router = APIRouter(
    prefix="/database",
    tags=["Database"],
)


@router.get("/health")
def database_health():
    """
    Check PostgreSQL and Neo4j connectivity.
    """

    postgres_status = "Disconnected"
    neo4j_status = "Disconnected"

    postgres_error = None
    neo4j_error = None

    db = None

    # PostgreSQL
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        postgres_status = "Connected"

    except Exception as e:
        postgres_error = str(e)

    finally:
        if db is not None:
            db.close()

    # Neo4j
    try:
        driver = get_driver()

        with driver.session() as session:
            session.run("RETURN 1")

        neo4j_status = "Connected"

    except Exception as e:
        neo4j_error = str(e)

    return {
        "postgres": {
            "status": postgres_status,
            "error": postgres_error,
        },
        "neo4j": {
            "status": neo4j_status,
            "error": neo4j_error,
        },
    }


@router.get("/postgres")
def postgres_health():
    """
    PostgreSQL health endpoint.
    """

    db = None

    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))

        return {
            "status": "Connected",
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )

    finally:
        if db is not None:
            db.close()


@router.get("/neo4j")
def neo4j_health():
    """
    Neo4j health endpoint.
    """

    try:
        driver = get_driver()

        with driver.session() as session:
            session.run("RETURN 1")

        return {
            "status": "Connected",
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )