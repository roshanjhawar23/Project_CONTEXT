from fastapi import APIRouter
from sqlalchemy import text

from backend.app.db.neo4j import driver
from backend.app.db.postgres import engine

router = APIRouter(
    prefix="/database",
    tags=["Database"],
)


@router.get("/health")
def database_health():

    postgres = False
    neo4j = False

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        postgres = True
    except Exception:
        pass

    try:
        with driver.session() as session:
            session.run("RETURN 1")
        neo4j = True
    except Exception:
        pass

    return {
        "postgres": postgres,
        "neo4j": neo4j,
    }