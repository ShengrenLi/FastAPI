"""FastAPI 应用入口：创建 app、注册中间件、挂载路由"""

from fastapi import FastAPI

from middleware import log_middleware1, log_middleware2
from routers import basic, book, news, user

# 创建FastAPI实例
app = FastAPI()

# 注册中间件（洋葱模型：后注册的先执行，与原来的 @app.middleware 装饰器行为一致）
app.middleware("http")(log_middleware1)
app.middleware("http")(log_middleware2)

# 注册各模块路由
app.include_router(basic.router)
app.include_router(book.router)
app.include_router(news.router)
app.include_router(user.router)
