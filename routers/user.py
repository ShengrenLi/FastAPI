"""用户路由：路径参数、请求体、依赖注入练习"""

from fastapi import APIRouter, Depends

from dependencies import common_pagination
from schemas import User

router = APIRouter(tags=["用户"])


# 练习
@router.get("/user/hello")
async def user_hello():
    return {"msg": "我正在学习FastAPI"}


# 练习
@router.get("/user/{id}")
async def get_user(id: int):
    return {"user_id": id, "name": f"普通用户 {id}"}


@router.post("/register")
async def register(user: User):
    return user


# 依赖注入练习：用户列表复用分页逻辑
@router.get("/user_list")
async def get_user_list_dep(pagination: dict = Depends(common_pagination)):
    return pagination
