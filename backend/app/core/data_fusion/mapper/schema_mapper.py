from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

import pandas as pd

from backend.app.core.data_fusion.mapper.mapping_registry import MappingRegistry
from backend.app.core.data_fusion.models.unified_models import (
    Alert,
    Incident,
    Machine,
    MachineHealth,
    Maintenance,
    OperatingCondition,
    SensorReading,
    UnifiedDataset,
)


class SchemaMapper:
    """
    Converts heterogeneous industrial datasets into the
    Unified Operational Schema (UOS).

    Supported datasets:
        - AI4I Predictive Maintenance
        - NASA Turbofan
        - Future SCADA datasets
        - PLC exports
        - CSV / Excel industrial datasets
    """

    def __init__(self):

        self.registry = MappingRegistry()

    # ==========================================================
    # Helper Functions
    # ==========================================================

    @staticmethod
    def _safe_value(
        row: Dict[str, Any],
        column: Optional[str],
        default: Any = None,
    ) -> Any:
        """
        Safely retrieve a value from a dataset row.
        """

        if not column:
            return default

        if column not in row:
            return default

        value = row[column]

        if pd.isna(value):
            return default

        return value

    @staticmethod
    def _to_float(value: Any, default: float = 0.0) -> float:
        """
        Safely convert value to float.
        """

        if value is None:
            return default

        try:
            return float(value)

        except Exception:
            return default

    @staticmethod
    def _to_int(value: Any, default: int = 0) -> int:
        """
        Safely convert value to integer.
        """

        if value is None:
            return default

        try:
            return int(value)

        except Exception:
            return default

    @staticmethod
    def _to_datetime(value: Any) -> Optional[datetime]:
        """
        Convert timestamp into datetime.
        """

        if value is None:
            return None

        if isinstance(value, datetime):
            return value

        try:
            return pd.to_datetime(value)

        except Exception:
            return None

    @staticmethod
    def _status_from_failure(flag: int) -> str:
        """
        AI4I Failure Mapping.
        """

        return "FAILED" if flag else "HEALTHY"

    @staticmethod
    def _criticality_from_type(machine_type: str) -> str:

        if machine_type == "H":
            return "HIGH"

        if machine_type == "M":
            return "MEDIUM"

        return "LOW"

    @staticmethod
    def _health_score(
        failure_probability: float,
        failure: int,
    ) -> float:
        """
        Estimate health score.

        100 = Healthy
        0 = Failed
        """

        if failure:
            return 0.0

        score = 100 - (failure_probability * 100)

        if score < 0:
            score = 0

        if score > 100:
            score = 100

        return round(score, 2)

    @staticmethod
    def _failure_probability(row: Dict[str, Any]) -> float:
        """
        Estimate failure probability.

        AI4I:
            Failure = 1
            No Failure = 0

        NASA:
            Future RUL model can override.
        """

        if "Machine failure" in row:
            return 1.0 if row["Machine failure"] else 0.0

        return 0.0

    @staticmethod
    def _rul(row: Dict[str, Any]) -> Optional[float]:
        """
        Remaining Useful Life.

        NASA datasets provide this.
        AI4I generally does not.
        """

        if "RUL" in row:
            return float(row["RUL"])

        return None

    @staticmethod
    def _provenance(
        dataset_name: str,
        row_number: int,
    ) -> Dict[str, Any]:

        return {
            "source_dataset": dataset_name,
            "source_row": row_number,
        }

    # ==========================================================
    # Entity Mapping Methods
    # (Part 2 continues here)
    # ==========================================================
        # ==========================================================
    # Machine Mapping
    # ==========================================================

    def map_machine(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        dataset_name: str,
        row_number: int,
    ) -> Machine:

        machine_map = mapping["machine"]

        machine_type = self._safe_value(
            row,
            machine_map.get("machine_type"),
            "UNKNOWN",
        )

        return Machine(
            machine_id=str(
                self._safe_value(
                    row,
                    machine_map["machine_id"],
                )
            ),
            machine_name=str(
                self._safe_value(
                    row,
                    machine_map.get("machine_name"),
                    "",
                )
            )
            or None,
            machine_type=str(machine_type),
            manufacturer=self._safe_value(
                row,
                machine_map.get("manufacturer"),
            ),
            zone=self._safe_value(
                row,
                machine_map.get("zone"),
            ),
            status="ACTIVE",
            criticality=self._criticality_from_type(
                str(machine_type)
            ),
            **self._provenance(dataset_name, row_number),
        )

    # ==========================================================
    # Sensor Mapping
    # ==========================================================

    def map_sensors(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        machine_id: str,
        dataset_name: str,
        row_number: int,
    ) -> List[SensorReading]:

        sensors = []

        sensor_map = mapping.get("sensors", {})

        timestamp = self._to_datetime(
            self._safe_value(
                row,
                sensor_map.get("timestamp"),
            )
        )

        unit_map = sensor_map.get("units", {})

        for sensor_name, column in sensor_map.items():

            if sensor_name in ("timestamp", "units"):
                continue

            value = self._safe_value(row, column)

            if value is None:
                continue

            sensors.append(
                SensorReading(
                    machine_id=machine_id,
                    sensor_name=sensor_name,
                    sensor_value=self._to_float(value),
                    unit=unit_map.get(sensor_name, ""),
                    timestamp=timestamp,
                    quality="GOOD",
                    **self._provenance(
                        dataset_name,
                        row_number,
                    ),
                )
            )

        return sensors

    # ==========================================================
    # Operating Conditions
    # ==========================================================

    def map_operating_conditions(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        machine_id: str,
        dataset_name: str,
        row_number: int,
    ) -> List[OperatingCondition]:

        conditions = []

        operating_map = mapping.get(
            "operating_conditions",
            {},
        )

        timestamp = self._to_datetime(
            self._safe_value(
                row,
                operating_map.get("timestamp"),
            )
        )

        for condition_name, column in operating_map.items():

            if condition_name == "timestamp":
                continue

            value = self._safe_value(row, column)

            if value is None:
                continue

            conditions.append(
                OperatingCondition(
                    machine_id=machine_id,
                    condition_name=condition_name,
                    condition_value=value,
                    timestamp=timestamp,
                    **self._provenance(
                        dataset_name,
                        row_number,
                    ),
                )
            )

        return conditions

    # ==========================================================
    # Machine Health
    # ==========================================================

    def map_machine_health(
        self,
        row: Dict[str, Any],
        machine_id: str,
        dataset_name: str,
        row_number: int,
    ) -> MachineHealth:

        probability = self._failure_probability(row)

        failure = int(probability == 1)

        return MachineHealth(
            machine_id=machine_id,
            health_score=self._health_score(
                probability,
                failure,
            ),
            remaining_useful_life=self._rul(row),
            failure_probability=probability,
            health_status=self._status_from_failure(
                failure
            ),
            updated_at=datetime.utcnow(),
            **self._provenance(
                dataset_name,
                row_number,
            ),
        )

    # ==========================================================
    # Maintenance
    # ==========================================================

    def map_maintenance(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        machine_id: str,
        dataset_name: str,
        row_number: int,
    ) -> Optional[Maintenance]:

        if "maintenance" not in mapping:
            return None

        maintenance_map = mapping["maintenance"]

        maintenance_type = self._safe_value(
            row,
            maintenance_map.get("maintenance_type"),
        )

        if maintenance_type is None:
            return None

        return Maintenance(
            machine_id=machine_id,
            maintenance_type=str(maintenance_type),
            maintenance_status=str(
                self._safe_value(
                    row,
                    maintenance_map.get(
                        "maintenance_status"
                    ),
                    "UNKNOWN",
                )
            ),
            scheduled_date=self._to_datetime(
                self._safe_value(
                    row,
                    maintenance_map.get(
                        "scheduled_date"
                    ),
                )
            ),
            completed_date=self._to_datetime(
                self._safe_value(
                    row,
                    maintenance_map.get(
                        "completed_date"
                    ),
                )
            ),
            **self._provenance(
                dataset_name,
                row_number,
            ),
        )

    # ==========================================================
    # Incident
    # ==========================================================

    def map_incident(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        machine_id: str,
        row_number: int,
        dataset_name: str,
    ) -> Optional[Incident]:

        if "incident" not in mapping:
            return None

        incident_map = mapping["incident"]

        severity = self._safe_value(
            row,
            incident_map.get("severity"),
        )

        if severity is None:
            return None

        return Incident(
            incident_id=f"{machine_id}_{row_number}",
            machine_id=machine_id,
            incident_type=str(
                self._safe_value(
                    row,
                    incident_map.get("incident_type"),
                    "UNKNOWN",
                )
            ),
            severity=str(severity),
            timestamp=self._to_datetime(
                self._safe_value(
                    row,
                    incident_map.get("timestamp"),
                )
            ),
            description=self._safe_value(
                row,
                incident_map.get("description"),
            ),
            **self._provenance(
                dataset_name,
                row_number,
            ),
        )

    # ==========================================================
    # Alert
    # ==========================================================

    def map_alert(
        self,
        row: Dict[str, Any],
        mapping: Dict[str, Any],
        machine_id: str,
        row_number: int,
        dataset_name: str,
    ) -> Optional[Alert]:

        if "alert" not in mapping:
            return None

        alert_map = mapping["alert"]

        severity = self._safe_value(
            row,
            alert_map.get("severity"),
        )

        if severity is None:
            return None

        return Alert(
            alert_id=f"ALERT_{machine_id}_{row_number}",
            machine_id=machine_id,
            severity=str(severity),
            reason=str(
                self._safe_value(
                    row,
                    alert_map.get("reason"),
                    "Unknown",
                )
            ),
            timestamp=self._to_datetime(
                self._safe_value(
                    row,
                    alert_map.get("timestamp"),
                )
            ),
            resolved=False,
            **self._provenance(
                dataset_name,
                row_number,
            ),
        )
        # ==========================================================
    # Map Single Row
    # ==========================================================

    def map_row(
        self,
        row: Dict[str, Any],
        dataset_name: str,
        row_number: int,
    ) -> UnifiedDataset:
        """
        Convert a single dataset row into a UnifiedDataset containing
        one or more normalized entities.
        """

        dataset = UnifiedDataset()

        mapping = self.registry.get_mapping(dataset_name)

        if mapping is None:
            raise ValueError(
                f"No mapping registered for dataset '{dataset_name}'"
            )

        # ---------------- Machine ----------------

        machine = self.map_machine(
            row=row,
            mapping=mapping,
            dataset_name=dataset_name,
            row_number=row_number,
        )

        dataset.machines.append(machine)

        machine_id = machine.machine_id

        # ---------------- Sensors ----------------

        dataset.sensor_readings.extend(
            self.map_sensors(
                row=row,
                mapping=mapping,
                machine_id=machine_id,
                dataset_name=dataset_name,
                row_number=row_number,
            )
        )

        # -------- Operating Conditions -----------

        dataset.operating_conditions.extend(
            self.map_operating_conditions(
                row=row,
                mapping=mapping,
                machine_id=machine_id,
                dataset_name=dataset_name,
                row_number=row_number,
            )
        )

        # ------------ Machine Health -------------

        dataset.machine_health.append(
            self.map_machine_health(
                row=row,
                machine_id=machine_id,
                dataset_name=dataset_name,
                row_number=row_number,
            )
        )

        # -------------- Maintenance -------------

        maintenance = self.map_maintenance(
            row=row,
            mapping=mapping,
            machine_id=machine_id,
            dataset_name=dataset_name,
            row_number=row_number,
        )

        if maintenance is not None:
            dataset.maintenance.append(maintenance)

        # ---------------- Incident ---------------

        incident = self.map_incident(
            row=row,
            mapping=mapping,
            machine_id=machine_id,
            dataset_name=dataset_name,
            row_number=row_number,
        )

        if incident is not None:
            dataset.incidents.append(incident)

        # ---------------- Alert ------------------

        alert = self.map_alert(
            row=row,
            mapping=mapping,
            machine_id=machine_id,
            dataset_name=dataset_name,
            row_number=row_number,
        )

        if alert is not None:
            dataset.alerts.append(alert)

        return dataset

    # ==========================================================
    # Map Entire Dataset
    # ==========================================================

    def map_dataset(
        self,
        dataframe: pd.DataFrame,
        dataset_name: str,
    ) -> UnifiedDataset:
        """
        Convert an entire dataframe into a UnifiedDataset.
        """

        unified = UnifiedDataset()

        unified.metadata = {
            "dataset_name": dataset_name,
            "rows_processed": len(dataframe),
            "processed_at": datetime.utcnow().isoformat(),
        }

        for row_number, (_, row) in enumerate(
            dataframe.iterrows(),
            start=1,
        ):

            try:

                mapped = self.map_row(
                    row=row.to_dict(),
                    dataset_name=dataset_name,
                    row_number=row_number,
                )

                unified.machines.extend(mapped.machines)

                unified.sensor_readings.extend(
                    mapped.sensor_readings
                )

                unified.operating_conditions.extend(
                    mapped.operating_conditions
                )

                unified.machine_health.extend(
                    mapped.machine_health
                )

                unified.maintenance.extend(
                    mapped.maintenance
                )

                unified.incidents.extend(
                    mapped.incidents
                )

                unified.alerts.extend(
                    mapped.alerts
                )

            except Exception as ex:

                print(
                    f"[SchemaMapper] "
                    f"Skipped row {row_number}: {ex}"
                )

                continue

        return unified

    # ==========================================================
    # Convenience API
    # ==========================================================

    def __call__(
        self,
        dataframe: pd.DataFrame,
        dataset_name: str,
    ) -> UnifiedDataset:
        """
        Enables:

            mapper(df, "AI4I")
        """

        return self.map_dataset(
            dataframe=dataframe,
            dataset_name=dataset_name,
        )