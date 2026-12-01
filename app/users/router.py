from fastapi import APIRouter, HTTPException,Response, Depends
from app.users.auth import get_password_hash
from app.users.schemas import SUserRegister
from app.users.dao import UsersDAO
from app.users.auth import auth_user
from app.users.models import Users
from app.users.dependencies import get_current_user
from app.users.models import Users
from app.users.auth import auth_user, create_access_token, get_password_hash


router = APIRouter(
    prefix="/users",
    tags=["auth && Пользователи"]
)

@router.post("/register")
async def register_user(user_data: SUserRegister):
    existing_email = await UsersDAO.find_one_or_none(email=user_data.email)
    print(existing_email)
    if existing_email:
        raise HTTPException(status_code=500)

    hashed_password = get_password_hash(user_data.password)
    await UsersDAO.add(email = user_data.email, hashed_password=hashed_password)
    return {"status": "ok"}


@router.post("/loggin")
async def loggin_User(response: Response, user_data: SUserRegister):
    user = await auth_user(user_data.email, user_data.password)
    if not user:
        raise HTTPException(status_code=401)
    access_token = create_access_token({"sub": str(user.id)})
    response.set_cookie("booking_access_token", access_token)
    return access_token

@router.post("/logout")
async def logout_user(response: Response):
    response.delete_cookie("booking_access_token")
    return "booking_access_token is delete"

@router.get("/me")
async def read_me(current_user: Users = Depends(get_current_user)):
    return current_user

@router.post("/all")
async def read_all(current_user: Users = Depends(get_current_user)):
    return await UsersDAO.find_all()