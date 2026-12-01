from datetime import date

from fastapi import APIRouter, Depends, HTTPException

from app.booking.dao import BookingDAO
from app.booking.schemas import SBooking
from app.users.dependencies import get_current_user
from app.users.models import Users

router = APIRouter(
    prefix="/bookings",
    tags=["Бронирования"],
)


@router.get("/b")
async def get_bookings(
    user: Users = Depends(get_current_user),
) -> list[SBooking]:
    return await BookingDAO.find_all(user_id=user.id)


@router.post("/b")
async def add_bookings(
    room_id: int,
    date_from: date,
    date_to: date,
    user: Users = Depends(get_current_user),
):
    booking = await BookingDAO.add_booking(user.id, room_id, date_from, date_to)
    if not booking:
        raise HTTPException(
            status_code=409
        )
    return booking
