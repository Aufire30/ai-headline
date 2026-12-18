# import bcrypt
#
# # 密码加密
# def get_hash_password(password: str) -> str:
#     # bcrypt 原生限制最多 72 字节
#     pw_bytes = password.encode("utf-8")[:72]
#     salt = bcrypt.gensalt()
#     return bcrypt.hashpw(pw_bytes, salt).decode("utf-8")
#
# # 验证密码明文和密文是否一致
# def password_verify(plain_password: str, hashed_password: str) -> bool:
#     pw_bytes = plain_password.encode("utf-8")[:72]
#     hash_bytes = hashed_password.encode("utf-8")
#     return bcrypt.checkpw(pw_bytes, hash_bytes)

import bcrypt

def get_hash_password(password: str) -> str:
    # 将密码转为 bytes 并生成盐值进行哈希
    pwd_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pwd_bytes, salt)
    return hashed.decode("utf-8")

def password_verify(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )
