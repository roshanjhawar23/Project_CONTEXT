from fastapi import APIRouter

router = APIRouter(
    prefix="/decision",
    tags=["Decision"],
)


@router.get("/")
def decision():
    return {
        "message": "Decision API is working"
    }