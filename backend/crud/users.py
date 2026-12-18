import uuid
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.users import User, UserToken
from schemas.users import UserRequest
from utils import security
from utils.security import password_verify


# 查询用户名是否已经存在
async def get_user_by_username(db:AsyncSession,username:str):
    query = select(User).where(User.username == username)
    result = await db.execute(query)
    return result.scalar_one_or_none()

# 创建用户
async def create_user(db:AsyncSession,user_data:UserRequest):
    # 密码加密
    hashed_password = security.get_hash_password(user_data.password)
    user = User(username = user_data.username,password = hashed_password)
    db.add(user)
    await db.commit()
    await db.refresh(user) # 从数据库获取到最新的数据
    return user

# 生成Token
async def create_token(db:AsyncSession,user_id:int):
    token = str(uuid.uuid4())
    # 设置过期时间
    expires_at = datetime.now() + timedelta(days = 7)
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()

    if user_token: # 如果有就更新
        user_token.token = token
        user_token.expires_at = expires_at
    else:   # 如果没有就添加
        user_token = UserToken(user_id = user_id,token = token,expires_at =expires_at)
        db.add(user_token)
        await db.commit()

    return token

# 验证用户状态
async def authenticate_user(db:AsyncSession,username:str,password:str):
    user = await get_user_by_username(db,username)
    if not user:
        return None
    if not security.password_verify(password,user.password):
        return None

    return user