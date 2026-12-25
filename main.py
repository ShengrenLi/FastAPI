from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI()

# 创建FastAPI实例
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

# 练习
@app.get("/user/hello")
async def user_hello():
    return {"msg": "我正在学习FastAPI"}

@app.get("/book/{id}")
async def get_book(id: int):
    return {"book_id": id, "title": f"这是第 {id} 本书"}

# 练习
@app.get("/user/{id}")
async def get_user(id: int):
    return {"user_id": id, "name": f"普通用户 {id}"}

# 类型注解--Path参数类型注解, ...代表必填，gt表示大于，lt表示小于
@app.get("/book_path/{id}")
async def get_book_path(id: int = Path(..., title="书籍id", description="The ID of the book to get", ge=1, le=1000)):
    return {"book_id": id, "title": f"这是第 {id} 本书"}

# 需求：查找书籍的作者，路径参数 name, 长度范围 2-10
@app.get("/book_author/{name}")
async def get_author(name: str = Path(..., title="作者名",
                                      min_length=2, max_length=10,
                                      description="The name of the author to get")):
    return {"author_name": name, "message": f"作者 {name} 的书籍相关信息"}

#类型注解-Query参数类型注解, gt表示大于，lt表示小于
# 需求 查询新闻 -> 分页, skip: 跳过的记录数， limit: 返回的记录数
# 注意：静态路径 /news/news_list 必须写在 /news/{id} 之前，否则会被 {id} 抢先匹配
@app.get("/news/news_list")
async def get_news_list(
    skip: int = Query(0, description="The number of records to skip", ge=0, lt=100),
    limit: int = Query(10, description="The number of records to return", ge=1, le=100)):
    return {"skip": skip, "limit": limit}

# Query练习
@app.get("/query/book")
async def query_book(
    type: str = Query(description="The number of records to skip", min_length=5, max_length=255),
    price: int = Query(50, description="The number of records to return", ge=50, le=100)):
    return {"type": type, "price": price}

# Path练习1
@app.get("/news/id/{id}")
async def get_news(id: int = Path(..., title="新闻id", description="The ID of the news to get", ge=1, le=100)):
    return {"news_id": id, "title": f"这是第 {id} 条新闻"}

# Path练习2
@app.get("/news/name/{name}")
async def get_news_name(name: str = Path(..., description="The name of the news to get", min_length=3, max_length=20)):
    return {"news_name": name, "msg": f"新闻{name}的相关信息"}

# 请求体 - 注册：用户名和密码 -> str
class User(BaseModel):
    username: str = Field(default="张三", description="The username of the user", min_length=2, max_length=20)
    password: str = Field(description="The password of the user", min_length=6, max_length=100)

@app.post("/register")
async def register(user: User):
    return user

# 练习请求体
class Book(BaseModel):
    name: str = Field(..., description="The name of the book", min_length=2, max_length=20)
    author: str = Field(description="The author of the book", min_length=2, max_length=10)
    publisher: str = Field(default="黑马出版社", description="The publisher of the book")
    price: float = Field(..., description="The price of the book", ge=0)
@app.post("/add_book")
async def add_book(book: Book):
    return book