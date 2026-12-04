from pydantic import BaseModel

# 用户注册类型校验
class UserRequest(BaseModel):
    username:str
    password:str