from datetime import datetime, timezone
from fastapi import Request, Depends, HTTPException
from jose import jwt, JWTError

from app.config import settings


from app.users.dao import UsersDAO
from app.users.models import Users


def get_token(request: Request):
    token = request.cookies.get("booking_access_token")
    if not token:
        raise HTTPException(status_code=401)
    return token


async def get_current_user(token: str = Depends(get_token)):
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, settings.ALGORITM
        )
    except JWTError:
        raise  HTTPException(status_code=401)

    expire: str = payload.get("exp")
    if (not expire) or (int(expire) < datetime.now(timezone.utc).timestamp()):
        raise  HTTPException(status_code=401)

    user_id: str = payload.get("sub")
    if not user_id:
        raise UserIsNotPresentException

    user = await UsersDAO.find_by_id(int(user_id))
    if not user:
        raise  HTTPException(status_code=401)

    return user


async def get_current_user_admin(current_user: Users = Depends(get_current_user)):
    # if current_user.role != "admin":
    #     raise UserIsNotPresentException
    return current_user
