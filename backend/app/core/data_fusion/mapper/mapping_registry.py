"""
Mapping Registry

Defines how every supported dataset maps into the
Unified Operational Schema (UOS).

This file intentionally contains NO business logic.

The SchemaMapper consumes these mappings to transform
heterogeneous industrial datasets into UnifiedDataset objects.

To support a new dataset:
    1. Add a new mapping dictionary.
    2. Register it inside MappingRegistry.
"""

from typing import Dict, List


# ==========================================================
# AI4I Predictive Maintenance Dataset
# ==========================================================

AI4I_MAPPING = {

    # ------------------------------------------------------
    # Machine
    # ------------------------------------------------------

    "machine": {

        "machine_id": "Machine ID",
        "machine_name": "Product ID",
        "machine_type": "Type",
        "manufacturer": None,
        "zone": None

    },

    # ------------------------------------------------------
    # Sensors
    # ------------------------------------------------------

    "sensors": {

        "air_temperature": "Air temperature [K]",

        "process_temperature": "Process temperature [K]",

        "rotational_speed": "Rotational speed [rpm]",

        "torque": "Torque [Nm]",

        "timestamp": None,

        "units": {

            "air_temperature": "K",
            "process_temperature": "K",
            "rotational_speed": "rpm",
            "torque": "Nm"

        }

    },

    # ------------------------------------------------------
    # Operating Conditions
    # ------------------------------------------------------

    "operating_conditions": {

        "tool_wear": "Tool wear [min]",

        "product_type": "Type",

        "timestamp": None

    },

    # ------------------------------------------------------
    # Health
    # ------------------------------------------------------

    "health": {

        "failure": "Machine failure",

        "remaining_useful_life": None

    },

    # ------------------------------------------------------
    # Maintenance
    # ------------------------------------------------------

    "maintenance": {

        "maintenance_type": "Type",

        "maintenance_status": None,

        "scheduled_date": None,

        "completed_date": None

    },

    # ------------------------------------------------------
    # Incident
    # ------------------------------------------------------

    "incident": {

        "incident_type": "Machine failure",

        "severity": "Machine failure",

        "timestamp": None,

        "description": None

    },

    # ------------------------------------------------------
    # Alert
    # ------------------------------------------------------

    "alert": {

        "severity": "Machine failure",

        "reason": "Machine failure",

        "timestamp": None

    }

}


# ==========================================================
# NASA Turbofan Dataset
# ==========================================================

NASA_MAPPING = {

    # ------------------------------------------------------
    # Machine
    # ------------------------------------------------------

    "machine": {

        "machine_id": "unit",

        "machine_name": None,

        "machine_type": None,

        "manufacturer": None,

        "zone": None

    },

    # ------------------------------------------------------
    # Sensors
    # ------------------------------------------------------

    "sensors": {

        **{
            f"sensor_{i}": f"sensor_{i}"
            for i in range(1, 22)
        },

        "timestamp": None,

        "units": {

            **{
                f"sensor_{i}": ""
                for i in range(1, 22)
            }

        }

    },

    # ------------------------------------------------------
    # Operating Conditions
    # ------------------------------------------------------

    "operating_conditions": {

        "setting_1": "setting_1",

        "setting_2": "setting_2",

        "setting_3": "setting_3",

        "timestamp": None

    },

    # ------------------------------------------------------
    # Health
    # ------------------------------------------------------

    "health": {

        "failure": None,

        "remaining_useful_life": "RUL"

    }

}


# ==========================================================
# Registry Class
# ==========================================================


class MappingRegistry:
    """
    Central registry for all supported datasets.
    """

    def __init__(self):

        self._mappings = {

            "ai4i": AI4I_MAPPING,

            "nasa": NASA_MAPPING

        }

    # ------------------------------------------------------

    def get_mapping(self, dataset_name: str):

        if dataset_name is None:
            return None

        return self._mappings.get(dataset_name.lower())

    # ------------------------------------------------------

    def register_dataset(
        self,
        dataset_name: str,
        mapping: Dict
    ) -> None:

        self._mappings[dataset_name.lower()] = mapping

    # ------------------------------------------------------

    def supported_datasets(self) -> List[str]:

        return list(self._mappings.keys())

    # ------------------------------------------------------

    def has_dataset(
        self,
        dataset_name: str
    ) -> bool:

        if dataset_name is None:
            return False

        return dataset_name.lower() in self._mappings

    # ------------------------------------------------------

    @property
    def mappings(self):

        return self._mappings