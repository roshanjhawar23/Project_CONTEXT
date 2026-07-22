from neo4j import GraphDatabase

from backend.app.db.config import db_config


driver = GraphDatabase.driver(
    db_config.neo4j_uri,
    auth=(
        db_config.neo4j_username,
        db_config.neo4j_password,
    ),
)


def get_driver():
    return driver


def close_driver():
    driver.close()