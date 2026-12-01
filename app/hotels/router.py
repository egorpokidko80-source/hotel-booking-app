from datetime import date
from fastapi import APIRouter, HTTPException, Query

from app.hotels.dao import HotelDAO
from app.hotels.schemas import SHotel, SHotelInfo

router = APIRouter(
    prefix="/hotels",
    tags=["Отели"],
)


@router.get("///")
async def get_hotels_by_location_and_time(
    location: str,
    date_from: date = Query(..., description="2023-06-15"),
    date_to: date = Query(..., description="2023-06-30"),
) -> list[SHotelInfo]:
    if date_from > date_to:
        raise HTTPException(
            status_code=400,
        )
    return await HotelDAO.find_all(location, date_from, date_to)


@router.get("/id")
async def get_hotel_by_id(hotel_id: int) -> SHotel | None:
    return await HotelDAO.find_one_or_none(id=hotel_id)
