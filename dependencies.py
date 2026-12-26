"""公共依赖：多个路由共享的逻辑"""

from fastapi import Query


# 依赖注入--共享通用逻辑，减少代码重复
# 分页参数逻辑公用：新闻列表和用户列表
async def common_pagination(skip: int = Query(0, ge=0, lt=100), limit: int = Query(10, ge=1, le=100)):
    return {"skip": skip, "limit": limit}
