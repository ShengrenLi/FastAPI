"""基础路由：入门示例 + 响应类型练习"""

from fastapi import APIRouter
from fastapi.responses import FileResponse, HTMLResponse

router = APIRouter(tags=["基础"])


@router.get("/")
async def root():
    return {"message": "Hello World"}


@router.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


# 返回HTML
@router.get("/html")
async def get_html():
    return HTMLResponse("<h1>Hello, FastAPI!</h1>")


@router.get("/html/type", response_class=HTMLResponse)
async def get_html_type():
    return "<h1>Hello, type of FastAPI!</h1>"


# 返回响应对象
@router.get("/file")
async def get_file():
    file_path = "./resource/img/笔试.png"
    return FileResponse(file_path)
