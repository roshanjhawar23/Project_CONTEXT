from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.services.permit_service import PermitService

router = APIRouter(
    prefix="/permits",
    tags=["Permits"],
)


def get_service(db: Session) -> PermitService:
    return PermitService(db)


@router.get("/")
def get_all_permits(
    db: Session = Depends(get_db),
):
    """
    Retrieve all permits.
    """
    service = get_service(db)

    try:
        return service.get_all()

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve permits: {str(exc)}",
        )


@router.get("/{permit_id}")
def get_permit(
    permit_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve a permit by ID.
    """
    service = get_service(db)

    try:
        permit = service.get_by_id(permit_id)

        if permit is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Permit not found.",
            )

        return permit

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve permit: {str(exc)}",
        )


@router.get("/worker/{worker_id}")
def get_worker_permits(
    worker_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve permits assigned to a worker.
    """
    service = get_service(db)

    try:
        return service.get_by_worker(worker_id)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve worker permits: {str(exc)}",
        )


@router.get("/status/{status_name}")
def get_status_permits(
    status_name: str,
    db: Session = Depends(get_db),
):
    """
    Retrieve permits by status.
    """
    service = get_service(db)

    try:
        return service.get_by_status(status_name)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve permits: {str(exc)}",
        )


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_permit(
    payload: dict,
    db: Session = Depends(get_db),
):
    """
    Create a new permit.
    """
    service = get_service(db)

    try:
        return service.create(payload)

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create permit: {str(exc)}",
        )


@router.put("/{permit_id}")
def update_permit(
    permit_id: int,
    payload: dict,
    db: Session = Depends(get_db),
):
    """
    Update an existing permit.
    """
    service = get_service(db)

    try:
        updated = service.update(
            permit_id,
            payload,
        )

        if updated is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Permit not found.",
            )

        return updated

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update permit: {str(exc)}",
        )


@router.delete("/{permit_id}")
def delete_permit(
    permit_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete a permit.
    """
    service = get_service(db)

    try:
        deleted = service.delete(permit_id)

        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Permit not found.",
            )

        return {
            "success": True,
            "message": "Permit deleted successfully.",
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete permit: {str(exc)}",
        )


@router.get("/health")
def health():
    """
    Permit API health check.
    """
    return {
        "status": "healthy",
        "service": "Permit API",
    }