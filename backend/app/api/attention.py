from fastapi import APIRouter

router = APIRouter(
    prefix="/attention",
    tags=["Attention"],
)


@router.get("/")
def attention():
    return {
        "message": "Attention API is working"
    }