from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from backend.app.core.data_fusion.models.unified_models import UnifiedDataset
from backend.app.models.enums import MachineStatus, SensorStatus
from backend.app.models.machine import Machine
from backend.app.models.sensor import Sensor
from backend.app.repositories.machine_repository import machine_repository


class PostgresLoader:
    """
    Persists a UnifiedDataset into PostgreSQL.
    """

    def __init__(self, db: Session):
        self.db = db

    def load(
        self,
        dataset: UnifiedDataset,
        zone_id: int = 1,
    ) -> dict[str, int]:

        stats = {
            "machines_created": 0,
            "machines_skipped": 0,
            "machines_failed": 0,
            "sensors_created": 0,
            "sensor_failures": 0,
        }

        # --------------------------------------------------
        # Group sensors by machine for O(n) lookup
        # --------------------------------------------------

        sensors_by_machine = defaultdict(list)

        for sensor in dataset.sensor_readings:
            sensors_by_machine[str(sensor.machine_id)].append(sensor)

        # --------------------------------------------------
        # Load machines
        # --------------------------------------------------

        for machine_data in dataset.machines:

            machine_code = str(
                machine_data.machine_name or machine_data.machine_id
            )

            try:

                existing = machine_repository.get_by_machine_code(
                    self.db,
                    machine_code,
                )

                if existing:
                    stats["machines_skipped"] += 1
                    continue

                machine = Machine(
                    machine_code=machine_code,
                    name=f"Machine {machine_data.machine_id}",
                    category=machine_data.machine_type,
                    manufacturer=machine_data.manufacturer
                    or "Unknown",
                    status=MachineStatus.ACTIVE,
                    zone_id=zone_id,
                    last_service=datetime.utcnow(),
                    next_service=datetime.utcnow()
                    + timedelta(days=30),
                )

                self.db.add(machine)
                self.db.flush()

                stats["machines_created"] += 1

                # ------------------------------------------
                # Sensors
                # ------------------------------------------

                for sensor in sensors_by_machine.get(
                    str(machine_data.machine_id),
                    [],
                ):

                    try:

                        sensor_model = Sensor(
                            sensor_type=sensor.sensor_name,
                            machine_id=machine.machine_id,
                            status=SensorStatus.ACTIVE,
                            last_reading=float(sensor.sensor_value),
                            unit=sensor.unit,
                        )

                        self.db.add(sensor_model)

                        stats["sensors_created"] += 1

                    except Exception:

                        stats["sensor_failures"] += 1

                self.db.flush()

            except Exception:

                self.db.rollback()

                stats["machines_failed"] += 1

                continue

        self.db.commit()

        return stats