from pathlib import Path

import pandas as pd

from backend.app.core.data_fusion.adapters.base_adapter import BaseAdapter
from backend.app.core.data_fusion.mapper.schema_mapper import SchemaMapper
from backend.app.core.data_fusion.models.unified_models import UnifiedDataset
from backend.app.core.data_fusion.utils.validators import DatasetValidator


class CSVAdapter(BaseAdapter):

    def __init__(
        self,
        file_path: str | Path,
        dataset_name: str,
    ):

        super().__init__(file_path)

        self.dataset_name = dataset_name
        self.mapper = SchemaMapper(dataset_name)

    def load(
        self,
    ) -> UnifiedDataset:

        dataframe = pd.read_csv(self.file_path)

        dataset = UnifiedDataset()

        for _, row in dataframe.iterrows():

            row_dict = row.to_dict()

            if self.dataset_name == "ai4i":
                DatasetValidator.validate_ai4i_row(
                    row_dict
                )

            self.mapper.map_row(
                row_dict,
                dataset,
            )

        dataset.metadata = {

            "dataset": self.dataset_name,

            "rows": len(dataframe),

            "filename": self.filename,

        }

        return dataset