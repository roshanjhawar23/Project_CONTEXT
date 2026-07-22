from __future__ import annotations

from datetime import datetime
from typing import Dict, Any


class ImportStatistics:
    """
    Tracks dataset import statistics.
    """

    def __init__(self) -> None:

        self.started = datetime.utcnow()

        self.rows = 0

        self.created = 0

        self.skipped = 0

        self.sensors = 0

        self.failed = 0

    def machine_created(self) -> None:
        self.created += 1

    def machine_skipped(self) -> None:
        self.skipped += 1

    def sensor_created(self) -> None:
        self.sensors += 1

    def machine_failed(self) -> None:
        self.failed += 1

    def finish(self) -> Dict[str, Any]:

        duration = (
            datetime.utcnow() - self.started
        ).total_seconds()

        return {

            "status": "success",

            "rows_processed": self.rows,

            "machines_created": self.created,

            "machines_skipped": self.skipped,

            "machines_failed": self.failed,

            "sensors_created": self.sensors,

            "duration_seconds": round(
                duration,
                3,
            ),

            "finished_at": datetime.utcnow().isoformat(),

        }