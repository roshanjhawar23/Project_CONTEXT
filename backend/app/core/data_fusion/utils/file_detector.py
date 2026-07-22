from __future__ import annotations

from pathlib import Path

import pandas as pd


class FileDetector:
    """
    Detects supported file types and loads them into a pandas DataFrame.
    """

    SUPPORTED_EXTENSIONS = {
        ".csv",
        ".xlsx",
        ".xls",
        ".txt",
    }

    @classmethod
    def detect_extension(cls, file_path: str) -> str:

        extension = Path(file_path).suffix.lower()

        if extension not in cls.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        return extension

    @classmethod
    def load_dataframe(cls, file_path: str) -> pd.DataFrame:

        extension = cls.detect_extension(file_path)

        if extension == ".csv":
            return pd.read_csv(file_path)

        if extension in {".xlsx", ".xls"}:
            return pd.read_excel(file_path)

        if extension == ".txt":
            return pd.read_csv(file_path, sep=None, engine="python")

        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    @classmethod
    def row_count(cls, file_path: str) -> int:
        return len(cls.load_dataframe(file_path))

    @classmethod
    def column_count(cls, file_path: str) -> int:
        return len(cls.load_dataframe(file_path).columns)