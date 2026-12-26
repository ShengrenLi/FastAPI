"""Pydantic 模型：请求体 / 响应体结构定义"""

from pydantic import BaseModel, Field


# 请求体 - 注册：用户名和密码 -> str
class User(BaseModel):
    username: str = Field(default="张三", description="The username of the user", min_length=2, max_length=20)
    password: str = Field(description="The password of the user", min_length=6, max_length=100)


# 练习请求体
class Book(BaseModel):
    name: str = Field(..., description="The name of the book", min_length=2, max_length=20)
    author: str = Field(description="The author of the book", min_length=2, max_length=10)
    publisher: str = Field(default="黑马出版社", description="The publisher of the book")
    price: float = Field(..., description="The price of the book", ge=0)


# 自定义返回类型
class NewsType(BaseModel):
    id: int
    title: str
    content: str
