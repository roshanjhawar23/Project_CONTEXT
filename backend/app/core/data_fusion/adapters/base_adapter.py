from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from backend.app.core.data_fusion.models.unified_models import UnifiedDataset


class BaseAdapter(ABC):
    """
    Base class for every data source adapter.

    Every adapter must read a dataset and return
    one UnifiedDataset object.
    """

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.file_path}"
            )

    @property
    def filename(self) -> str:
        return self.file_path.name

    @property
    def extension(self) -> str:
        return self.file_path.suffix.lower()

    @abstractmethod
    def load(self) -> UnifiedDataset:
        """
        Read the dataset and convert it into
        the Unified Operational Schema.
        """
        raise NotImplementedError