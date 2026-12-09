from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def success_response(message:str = "success",data = None):
    content = {
        "code": 200,
        "message": message,
        "data": data
    }

    # 保证能把任何对象都能正常响应
    return JSONResponse(content = jsonable_encoder(content))