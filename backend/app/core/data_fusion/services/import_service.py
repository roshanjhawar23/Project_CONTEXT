from __future__ import annotations

from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from backend.app.core.data_fusion.services.fusion_service import FusionService


class ImportService:
    """
    High-level service responsible for importing industrial datasets.

    Responsibilities:
    - Validate input file
    - Detect dataset type (optional)
    - Invoke FusionService
    - Return standardized response
    """

    SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}

    def __init__(self, db: Session):
        self.db = db
        self.fusion_service = FusionService(db)

    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    def validate_file(self, file_path: str) -> None:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if path.suffix.lower() not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {path.suffix}"
            )

    # ---------------------------------------------------------
    # Dataset Detection
    # ---------------------------------------------------------

    def detect_dataset(self, dataset_name: str) -> str:
        """
        Normalize dataset name.

        Supported:
            - ai4i
            - nasa
        """

        dataset = dataset_name.strip().lower()

        aliases = {
            "ai4i": "ai4i",
            "ai4i2020": "ai4i",
            "ai4i_2020": "ai4i",
            "nasa": "nasa",
            "nasa_turbofan": "nasa",
            "cmapss": "nasa",
        }

        if dataset not in aliases:
            raise ValueError(
                f"Unsupported dataset '{dataset_name}'."
            )

        return aliases[dataset]

    # ---------------------------------------------------------
    # Import Dataset
    # ---------------------------------------------------------

    def import_dataset(
        self,
        file_path: str,
        dataset_name: str,
    ) -> dict[str, Any]:

        self.validate_file(file_path)

        dataset = self.detect_dataset(dataset_name)

        result = self.fusion_service.import_dataset(
            file_path=file_path,
            dataset_name=dataset,
        )

        return {
            "success": True,
            "message": "Dataset imported successfully.",
            "dataset": dataset,
            "result": result,
        }

    # ---------------------------------------------------------
    # Health Check
    # ---------------------------------------------------------

    def health(self) -> dict[str, Any]:
        return {
            "service": "ImportService",
            "status": "healthy",
            "supported_formats": sorted(self.SUPPORTED_EXTENSIONS),
            "supported_datasets": [
                "ai4i",
                "nasa",
            ],
        }