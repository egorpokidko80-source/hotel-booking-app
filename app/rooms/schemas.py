from pydantic import BaseModel
class SRoom(BaseModel):
    id: int
    hotel_id: int
    name: str
    description: str | None
    price: int
    services: list[str]
    quantity: int
    image_id: int

    model_config = {
        "from_attributes": True
    }


class SRoomInfo(SRooms):
    rooms_left: int
    total_cost: int