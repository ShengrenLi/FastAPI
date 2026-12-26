from fastapi import Depends, FastAPI, Path, Query, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse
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

# 返回HTML
@app.get("/html")
async def get_html():
    return HTMLResponse("<h1>Hello, FastAPI!</h1>")

@app.get("/html/type", response_class=HTMLResponse)
async def get_html_type():
    return "<h1>Hello, type of FastAPI!</h1>"

# 返回响应对象
@app.get("/file")
async def get_file():
    file_path = "./resource/img/笔试.png"
    return FileResponse(file_path)

# 自定义类型
class NewsType(BaseModel):
    id: int
    title: str
    content: str

@app.get("/newTypeNews/{id}", response_model=NewsType)
async def get_type_news(id: int):
    return {
        "id": id, 
        "title": f"这是第 {id} 条新闻", 
        "content": f"新闻内容 {id}"
    }

# 异常处理--需求-按id查询新闻，如果id不存在，返回404错误(id是1-6为整数)--重点
@app.get("/news_exception/{id}")
async def get_news_exception(id: int):
    id_list = [1, 2, 3, 4, 5, 6]
    if id not in id_list:
        raise HTTPException(status_code=404, detail=f"新闻 {id} 不存在")
    return {"news_id": id, "title": f"这是第 {id} 条新闻"}

# 中间件封装（包括日志，身份，跨域，响应头处理，性能监控都可以用）-- @app.middleware("http")  # 重点
# 多个中间件是洋葱模型，自下向上顺序依次开始执行
@app.middleware("http")
async def log_middleware1(request: Request, call_next):
    print("中间件1开始")
    response = await call_next(request)
    print("中间件1结束")
    return response

@app.middleware("http")
async def log_middleware2(request: Request, call_next):
    print("中间件2开始")
    response = await call_next(request)
    print("中间件2结束")
    return response

# 依赖注入--共享通用逻辑，减少代码重复
# 分页参数逻辑公用：新闻列表和用户列表
async def common_pagination(skip: int = Query(0, ge=0, lt=100), limit: int = Query(10, ge=1, le=100)):
    return {"skip": skip, "limit": limit}

@app.get("/news_list")
async def get_news_list_dep(pagination: dict = Depends(common_pagination)):
    return {"pagination": pagination}

@app.get("/user_list")
async def get_user_list_dep(pagination: dict = Depends(common_pagination)):
    return pagination