from sqlalchemy.orm import Session

from backend.app.services.worker_service import worker_service
from backend.app.services.machine_service import machine_service
from backend.app.services.sensor_service import sensor_service
from backend.app.services.permit_service import permit_service
from backend.app.services.incident_service import incident_service
from backend.app.services.maintenance_service import maintenance_service
from backend.app.services.alert_service import alert_service
from backend.app.services.shift_service import shift_service
from backend.app.services.zone_service import zone_service


class ContextService:
    """
    Operational Context Aggregation Service.

    Combines information from multiple domain services to provide
    a unified operational context for workers, machines, and zones.
    """

    def build_worker_context(
        self,
        db: Session,
        worker_id: int,
    ):
        worker = worker_service.get_worker(db, worker_id)

        if worker is None:
            return None

        return {
            "worker": worker,
            "shift": shift_service.get_shift(db, worker.shift_id),
            "zone": zone_service.get_zone(db, worker.zone_id),
            "permits": permit_service.get_worker_permits(db, worker.worker_id),
            "incidents": incident_service.get_worker_incidents(db, worker.worker_id),
            "alerts": alert_service.get_worker_alerts(db, worker.worker_id),
        }

    def build_machine_context(
        self,
        db: Session,
        machine_id: int,
    ):
        machine = machine_service.get_machine(db, machine_id)

        if machine is None:
            return None

        return {
            "machine": machine,
            "sensors": sensor_service.get_machine_sensors(db, machine.machine_id),
            "maintenance": maintenance_service.get_machine_tasks(
                db,
                machine.machine_id,
            ),
        }

    def build_zone_context(
        self,
        db: Session,
        zone_id: int,
    ):
        zone = zone_service.get_zone(db, zone_id)

        if zone is None:
            return None

        return {
            "zone": zone,
            "workers": worker_service.get_zone(db, zone.zone_id),
            "permits": permit_service.get_zone_permits(db, zone.zone_id),
            "incidents": incident_service.get_zone_incidents(db, zone.zone_id),
        }

    def build_dashboard_context(
        self,
        db: Session,
    ):
        return {
            "machines": machine_service.count(db),
            "workers": worker_service.count(db),
            "alerts": alert_service.count(db),
            "incidents": incident_service.count(db),
            "permits": permit_service.count(db),
            "sensors": sensor_service.count(db),
            "maintenance_tasks": maintenance_service.count(db),
            "zones": zone_service.count(db),
            "shifts": shift_service.count(db),
        }


context_service = ContextService()