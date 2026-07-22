from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.repositories.alert_repository import alert_repository
from backend.app.repositories.incident_repository import incident_repository
from backend.app.repositories.machine_repository import machine_repository
from backend.app.repositories.permit_repository import permit_repository
from backend.app.repositories.worker_repository import worker_repository
from backend.app.repositories.zone_repository import zone_repository

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get("/")
def get_dashboard(
    db: Session = Depends(get_db),
):
    """
    Returns dashboard statistics and demo operational context.
    """
    try:
        return {
            "workers": worker_repository.count(db),
            "machines": machine_repository.count(db),
            "zones": zone_repository.count(db),
            "permits": permit_repository.count(db),
            "alerts": alert_repository.count(db),
            "incidents": incident_repository.count(db),

            "system_health": [
                {"system": "Production Line", "status": "Healthy"},
                {"system": "Packaging Unit", "status": "Monitoring"},
                {"system": "Assembly Zone", "status": "Healthy"},
                {"system": "Boiler Section", "status": "Critical"},
                {"system": "Electrical Grid", "status": "Healthy"},
            ],

            "insights": [
                {
                    "id": 1,
                    "title": "Permit Conflict",
                    "description": "Maintenance Permit MP-203 overlaps with production.",
                    "severity": "High",
                },
                {
                    "id": 2,
                    "title": "Predictive Maintenance",
                    "description": "Machine M-204 may require maintenance within 2 hours.",
                    "severity": "Medium",
                },
                {
                    "id": 3,
                    "title": "Worker Safety",
                    "description": "No PPE violations detected in the latest cycle.",
                    "severity": "Low",
                },
            ],

            "metrics": [
                {"name": "Assembly", "utilization": 92, "safety": 98},
                {"name": "Packaging", "utilization": 84, "safety": 95},
                {"name": "Boiler", "utilization": 68, "safety": 71},
                {"name": "Warehouse", "utilization": 77, "safety": 97},
                {"name": "Utilities", "utilization": 88, "safety": 99},
            ],

            "recent_incidents": [
                {
                    "id": "INC-1024",
                    "severity": "High",
                    "location": "Boiler Section",
                    "status": "Open",
                    "timestamp": "22 Jul • 10:30 AM",
                    "assignedTeam": "Safety Team",
                },
                {
                    "id": "INC-1025",
                    "severity": "Medium",
                    "location": "Assembly Line",
                    "status": "Investigating",
                    "timestamp": "22 Jul • 09:10 AM",
                    "assignedTeam": "Maintenance",
                },
                {
                    "id": "INC-1026",
                    "severity": "Low",
                    "location": "Warehouse",
                    "status": "Resolved",
                    "timestamp": "21 Jul • 05:20 PM",
                    "assignedTeam": "Operations",
                },
            ],
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load dashboard: {str(exc)}",
        )