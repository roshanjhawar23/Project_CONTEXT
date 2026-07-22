from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.incident_service import IncidentService

router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


def get_service(db: Session) -> IncidentService:
    return IncidentService(db)


@router.get("/")
def get_all_incidents(
    db: Session = Depends(get_db),
):
    """
    Get all incidents.
    """
    service = get_service(db)

    try:
        return service.get_all()
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch incidents: {str(exc)}",
        )


@router.get("/{incident_id}")
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db),
):
    """
    Get incident by ID.
    """
    service = get_service(db)

    try:
        incident = service.get_by_id(incident_id)

        if incident is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found.",
            )

        return incident

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch incident: {str(exc)}",
        )


@router.get("/machine/{machine_id}")
def get_machine_incidents(
    machine_id: int,
    db: Session = Depends(get_db),
):
    """
    Get incidents for a machine.
    """
    service = get_service(db)

    try:
        return service.get_by_machine(machine_id)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch machine incidents: {str(exc)}",
        )


@router.get("/severity/{severity}")
def get_by_severity(
    severity: str,
    db: Session = Depends(get_db),
):
    """
    Get incidents by severity.
    """
    service = get_service(db)

    try:
        return service.get_by_severity(severity)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch incidents: {str(exc)}",
        )


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_incident(
    payload: dict,
    db: Session = Depends(get_db),
):
    """
    Create a new incident.
    """
    service = get_service(db)

    try:
        return service.create(payload)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create incident: {str(exc)}",
        )


@router.put("/{incident_id}")
def update_incident(
    incident_id: int,
    payload: dict,
    db: Session = Depends(get_db),
):
    """
    Update an existing incident.
    """
    service = get_service(db)

    try:
        updated = service.update(
            incident_id,
            payload,
        )

        if updated is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found.",
            )

        return updated

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update incident: {str(exc)}",
        )


@router.delete("/{incident_id}")
def delete_incident(
    incident_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete an incident.
    """
    service = get_service(db)

    try:
        deleted = service.delete(incident_id)

        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Incident not found.",
            )

        return {
            "success": True,
            "message": "Incident deleted successfully.",
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete incident: {str(exc)}",
        )