from fastapi import HTTPException,status
from os.path import exists

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.util import await_only
from starlette import status

from crud.users import get_user_by_username, create_user, authenticate_user
from schemas.users import UserRequest, UserAuthResponse, UserInfoResponse
from config.db_config import get_database
from crud import users
from utils.response import success_response

router = APIRouter(prefix="/api/user",tags=["users"])

@router.post("/register")
async def register(user_data:UserRequest,db:AsyncSession = Depends(get_database)):
    existing_user = await users.get_user_by_username(db,user_data.username)
    if existing_user:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,detail = "用户已经存在")
    user = await users.create_user(db,user_data)
    token = await users.create_token(db,user.id)
    # return {
    #     "code": 200,
    #     "message": "注册成功",
    #     "data": {
    #         "token": token,
    #         "userInfo": {
    #             "id": user.id,
    #             "username": user.username,
    #             "bio": user.bio,
    #             "avatar": user.avatar
    #         }
    #     }
    # }

    response_data = UserAuthResponse(token = token,user_info = UserInfoResponse.model_validate(user))
    return success_response(message = "注册成功",data = response_data)

@router.post("/login")
async def login(user_data:UserRequest,db:AsyncSession = Depends(get_database)):
    user = await authenticate_user(db,user_data.username,user_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="用户名或密码错误")
    token = await users.create_token(db,user.id)
    response_data = UserAuthResponse(token=token, user_info=UserInfoResponse.model_validate(user))
    return success_response(message = "登录成功",data=response_data)