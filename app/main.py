from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
from app.booking.router import router as router_booking

app.include_router(router_booking)
class Broning(BaseModel):
    adress: str
    idd: int
@app.post('/')
def bron(booking: Broning):
    return {"adres": booking.adress, "id": booking.idd}
