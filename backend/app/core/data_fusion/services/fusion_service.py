from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy.orm import Session

from backend.app.core.data_fusion.loaders.neo4j_loader import Neo4jLoader
from backend.app.core.data_fusion.loaders.postgres_loader import PostgresLoader
from backend.app.core.data_fusion.mapper.schema_mapper import SchemaMapper


class FusionService:
    """
    End-to-end orchestration for Data Fusion.

    Workflow:
        File
          ↓
        DataFrame
          ↓
        Schema Mapper
          ↓
        UnifiedDataset
          ↓
        PostgreSQL
          ↓
        Neo4j
    """

    def __init__(self, db: Session):

        self.db = db

        self.mapper = SchemaMapper()

        self.postgres_loader = PostgresLoader(db)

        self.neo4j_loader = Neo4jLoader()

    # ==========================================================
    # Read Dataset
    # ==========================================================

    def _read_dataframe(self, file_path: str) -> pd.DataFrame:

        suffix = Path(file_path).suffix.lower()

        if suffix == ".csv":
            return pd.read_csv(file_path)

        if suffix in [".xlsx", ".xls"]:
            return pd.read_excel(file_path)

        raise ValueError(f"Unsupported file format: {suffix}")

    # ==========================================================
    # Import Dataset
    # ==========================================================

    def import_dataset(
        self,
        file_path: str,
        dataset_name: str,
    ) -> dict:

        dataframe = self._read_dataframe(file_path)

        unified_dataset = self.mapper.map_dataset(
            dataframe,
            dataset_name,
        )

        postgres_stats = self.postgres_loader.load(
            unified_dataset
        )

        neo4j_stats = self.neo4j_loader.load(
            unified_dataset
        )

        return {
            "success": True,
            "dataset": dataset_name,
            "rows_processed": len(dataframe),
            "postgres": postgres_stats,
            "neo4j": neo4j_stats,
        }