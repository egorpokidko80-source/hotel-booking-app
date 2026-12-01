from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
from app.booking.router import router as router_booking
from app.users.router import router as router_users
from app.hotels.router import router as router_hotels

app.include_router(router_users)
app.include_router(router_booking)
app.include_router(router_hotels)