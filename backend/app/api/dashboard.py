from backend.app.repositories.worker_repository import worker_repository
from backend.app.repositories.machine_repository import machine_repository
from backend.app.repositories.zone_repository import zone_repository
from backend.app.repositories.permit_repository import permit_repository
from backend.app.repositories.alert_repository import alert_repository
from backend.app.repositories.incident_repository import incident_repository
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import traceback

from backend.app.api.deps import get_db
from backend.app.models.worker import Worker

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get("/")
def get_dashboard(db: Session = Depends(get_db)):
    try:
        workers = db.query(Worker).all()

        return {
            "workers": worker_repository.count(db),
            "machines": machine_repository.count(db),
            "zones": zone_repository.count(db),
            "permits": permit_repository.count(db),
            "alerts": alert_repository.count(db),
            "incidents": incident_repository.count(db),
        }

    except Exception as e:
        return {
        "error": str(e),
        "type": type(e).__name__,
        "traceback": traceback.format_exc(),
    }