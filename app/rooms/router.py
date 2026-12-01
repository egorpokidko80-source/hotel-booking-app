from fastapi import APIRouter

router = APIRouter(
    prefix="/Rooms",
    tags=["Комнаты"],
)

@router.