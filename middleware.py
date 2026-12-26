"""中间件：在 main.py 中注册"""

from fastapi import Request


# 中间件封装（包括日志，身份，跨域，响应头处理，性能监控都可以用）-- 重点
# 多个中间件是洋葱模型，自下向上顺序依次开始执行
async def log_middleware1(request: Request, call_next):
    print("中间件1开始")
    response = await call_next(request)
    print("中间件1结束")
    return response


async def log_middleware2(request: Request, call_next):
    print("中间件2开始")
    response = await call_next(request)
    print("中间件2结束")
    return response
