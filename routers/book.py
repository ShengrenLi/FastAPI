"""书籍路由：Path/Query 校验、请求体练习"""

from fastapi import APIRouter, Path, Query

from schemas import Book

router = APIRouter(tags=["书籍"])


@router.get("/book/{id}")
async def get_book(id: int):
    return {"book_id": id, "title": f"这是第 {id} 本书"}


# 类型注解--Path参数类型注解, ...代表必填，gt表示大于，lt表示小于
@router.get("/book_path/{id}")
async def get_book_path(id: int = Path(..., title="书籍id", description="The ID of the book to get", ge=1, le=1000)):
    return {"book_id": id, "title": f"这是第 {id} 本书"}


# 需求：查找书籍的作者，路径参数 name, 长度范围 2-10
@router.get("/book_author/{name}")
async def get_author(name: str = Path(..., title="作者名",
                                      min_length=2, max_length=10,
                                      description="The name of the author to get")):
    return {"author_name": name, "message": f"作者 {name} 的书籍相关信息"}


# Query练习
@router.get("/query/book")
async def query_book(
    type: str = Query(description="The number of records to skip", min_length=5, max_length=255),
    price: int = Query(50, description="The number of records to return", ge=50, le=100)):
    return {"type": type, "price": price}


@router.post("/add_book")
async def add_book(book: Book):
    return book
