from fastapi import APIRouter

router = APIRouter(
    prefix="/context",
    tags=["Context"],
)


@router.get("/")
def get_context():
    return {
        "message": "Context API is working"
    }