from backend.app.config.settings import settings


class DatabaseConfig:
    @property
    def postgres_url(self) -> str:
        return (
            f"postgresql://{settings.postgres_user}:"
            f"{settings.postgres_password}@"
            f"{settings.postgres_host}:"
            f"{settings.postgres_port}/"
            f"{settings.postgres_db}"
        )

    @property
    def neo4j_uri(self) -> str:
        return settings.neo4j_uri

    @property
    def neo4j_username(self) -> str:
        return settings.neo4j_username

    @property
    def neo4j_password(self) -> str:
        return settings.neo4j_password


db_config = DatabaseConfig()