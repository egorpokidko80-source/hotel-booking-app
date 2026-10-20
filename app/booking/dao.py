from app.database import async_session_maker
from app.dao.base import BaseDAO
from sqlalchemy import select
from app.booking.models import Booking
class BookingDAO(BaseDAO):
    model = Booking



