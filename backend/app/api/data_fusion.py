from __future__ import annotations

import shutil
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.api.deps import get_db
from backend.app.core.data_fusion.services.import_service import ImportService

router = APIRouter(
    prefix="/data-fusion",
    tags=["Data Fusion"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.get("/health")
def health():
    """
    Health endpoint for the Data Fusion module.
    """
    return {
        "status": "healthy",
        "service": "Data Fusion",
    }


@router.get("/supported")
def supported_formats(
    db: Session = Depends(get_db),
):
    """
    Returns supported datasets and file formats.
    """
    service = ImportService(db)
    return service.health()


@router.post("/import/{dataset_name}")
async def import_dataset(
    dataset_name: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Import an industrial dataset.
    """

    if file.filename is None:
        raise HTTPException(
            status_code=400,
            detail="No file uploaded.",
        )

    destination = UPLOAD_DIR / file.filename

    try:

        with destination.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        service = ImportService(db)

        return service.import_dataset(
            file_path=str(destination),
            dataset_name=dataset_name,
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        )

    finally:

        if destination.exists():
            destination.unlink()

        await file.close()


@router.post("/import/ai4i")
async def import_ai4i(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return await import_dataset(
        dataset_name="ai4i",
        file=file,
        db=db,
    )


@router.post("/import/nasa")
async def import_nasa(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return await import_dataset(
        dataset_name="nasa",
        file=file,
        db=db,
    )