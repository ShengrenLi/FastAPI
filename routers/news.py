"""新闻路由：Query 分页、自定义返回类型、异常处理、依赖注入练习"""

from fastapi import APIRouter, Depends, HTTPException, Path, Query

from dependencies import common_pagination
from schemas import NewsType

router = APIRouter(tags=["新闻"])


#类型注解-Query参数类型注解, gt表示大于，lt表示小于
# 需求 查询新闻 -> 分页, skip: 跳过的记录数， limit: 返回的记录数
# 注意：静态路径 /news/news_list 必须写在 /news/{id} 之前，否则会被 {id} 抢先匹配
@router.get("/news/news_list")
async def get_news_list(
    skip: int = Query(0, description="The number of records to skip", ge=0, lt=100),
    limit: int = Query(10, description="The number of records to return", ge=1, le=100)):
    return {"skip": skip, "limit": limit}


# Path练习1
@router.get("/news/id/{id}")
async def get_news(id: int = Path(..., title="新闻id", description="The ID of the news to get", ge=1, le=100)):
    return {"news_id": id, "title": f"这是第 {id} 条新闻"}


# Path练习2
@router.get("/news/name/{name}")
async def get_news_name(name: str = Path(..., description="The name of the news to get", min_length=3, max_length=20)):
    return {"news_name": name, "msg": f"新闻{name}的相关信息"}


# 自定义返回类型
@router.get("/newTypeNews/{id}", response_model=NewsType)
async def get_type_news(id: int):
    return {
        "id": id,
        "title": f"这是第 {id} 条新闻",
        "content": f"新闻内容 {id}"
    }


# 异常处理--需求-按id查询新闻，如果id不存在，返回404错误(id是1-6为整数)--重点
@router.get("/news_exception/{id}")
async def get_news_exception(id: int):
    id_list = [1, 2, 3, 4, 5, 6]
    if id not in id_list:
        raise HTTPException(status_code=404, detail=f"新闻 {id} 不存在")
    return {"news_id": id, "title": f"这是第 {id} 条新闻"}


# 依赖注入练习：新闻列表复用分页逻辑
@router.get("/news_list")
async def get_news_list_dep(pagination: dict = Depends(common_pagination)):
    return {"pagination": pagination}
