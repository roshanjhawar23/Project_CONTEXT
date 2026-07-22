from typing import Dict, List

from backend.app.core.data_fusion.models.unified_models import (
    Machine,
    SensorReading,
    Maintenance,
    Incident,
    UnifiedDataset,
)


class DatasetDeduplicator:
    """
    Removes duplicate entities before database insertion.
    """

    @staticmethod
    def deduplicate(dataset: UnifiedDataset) -> UnifiedDataset:

        machine_map: Dict[str, Machine] = {}

        for machine in dataset.machines:
            machine_map[str(machine.machine_id)] = machine

        dataset.machines = list(machine_map.values())

        sensor_map: Dict[str, SensorReading] = {}

        for sensor in dataset.sensor_readings:

            key = (
                f"{sensor.machine_id}_"
                f"{sensor.sensor_name}"
            )

            sensor_map[key] = sensor

        dataset.sensor_readings = list(sensor_map.values())

        maintenance_map: Dict[str, Maintenance] = {}

        for maintenance in dataset.maintenance:

            key = (
                f"{maintenance.machine_id}_"
                f"{maintenance.maintenance_type}"
            )

            maintenance_map[key] = maintenance

        dataset.maintenance = list(
            maintenance_map.values()
        )

        incident_map: Dict[str, Incident] = {}

        for incident in dataset.incidents:
            incident_map[
                incident.incident_id
            ] = incident

        dataset.incidents = list(
            incident_map.values()
        )

        return dataset