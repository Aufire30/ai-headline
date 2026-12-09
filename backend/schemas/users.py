from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


# 用户注册类型校验
class UserRequest(BaseModel):
    username:str
    password:str

# 封装可选参数作为基础类
class UserInfoBase(BaseModel):
    nickname: Optional[str] = Field(None, max_length=50, description="昵称")
    avatar: Optional[str] = Field(None, max_length=255, description="头像URL")
    gender: Optional[str] = Field(None, max_length=10, description="性别")
    bio: Optional[str] = Field(None, max_length=500, description="个人简介")

# 必填信息
class UserInfoResponse(UserInfoBase):
    id: int
    username: str

    model_config = ConfigDict(
        from_attributes=True  # 允许从ORM对象属性中取值
    )

# data数据类型
class UserAuthResponse(BaseModel):
    token: str
    user_info:UserInfoResponse = Field(...,alias = "userInfo")

    model_config = ConfigDict(
        populate_by_name=True, # 允许别名(alias)和字段名兼容
        from_attributes=True   # 允许从ORM对象属性中取值
    )