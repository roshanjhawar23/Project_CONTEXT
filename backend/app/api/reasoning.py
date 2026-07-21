from fastapi import APIRouter

router = APIRouter(
    prefix="/reasoning",
    tags=["Reasoning"],
)


@router.get("/")
def reasoning():
    return {
        "message": "Reasoning API is working"
    }