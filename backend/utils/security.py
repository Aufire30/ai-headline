import bcrypt
from passlib.context import CryptContext

# 创建密码上下文
pass_context = CryptContext(schemes=["bcrypt"],deprecated="auto")

# 密码加密
def get_hash_password(password: str) -> str:
    # 先截断到 72 字节以内，bcrypt 限制
    pw_bytes = password.encode("utf-8")[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pw_bytes, salt).decode("utf-8")
