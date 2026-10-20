from fastapi import APIRouter
from sqlalchemy import select
from app.booking.models import Booking
from app.database import async_session_maker
from app.booking.dao import BookingDAO
from app.booking.schemas import SBooking
from typing import List
router = APIRouter(
    prefix="/bookings",
    tags=["Бронирования"],
)

# Вариант для получения всех записей
# Измените строку 14 в файле router.py
# Измените строку 14 в файле router.py
@router.get(path="", response_model=List[SBooking])

async def get_bookings() -> List[SBooking]:
    return await BookingDAO.find_all()


