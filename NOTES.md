# FastAPI 学习笔记

> 每次提交后在本文件末尾追加一节：日期 + commit 说明 + 本次主要内容/知识点，方便按时间线复习。

## 2026-12-24 · init: FastAPI hello world project

- 初始化仓库：`.gitignore`（忽略 `.venv/`、`__pycache__/`、`.env`）+ `main.py`
- 第一个 FastAPI 应用：`app = FastAPI()`，用 `@app.get(...)` 装饰器定义接口
  - `GET /` → `{"message": "Hello World"}`
  - `GET /hello/{name}` → 路径参数 `name: str`

## 2026-12-26 · feat: Path / Query / Field 参数校验

### 核心区别：校验的数据在哪

| 注解 | 导入来源 | 校验的数据位置 | 示例 |
|---|---|---|---|
| `Path` | `fastapi` | URL 路径中的占位参数 `/book_path/{id}` | `id: int = Path(..., ge=1, le=1000)` |
| `Query` | `fastapi` | URL 查询参数 `?skip=0&limit=10` | `skip: int = Query(0, ge=0, lt=100)` |
| `Field` | `pydantic` | 请求体 JSON（Pydantic 模型字段） | `password: str = Field(..., min_length=6)` |

- 三者只是**参数位置**不同，校验能力通用：`ge/gt/le/lt`（数值范围）、`min_length/max_length`（字符串长度）、`title/description`（只影响 `/docs` 文档，不做校验）
- 必填 / 选填：
  - `...`（Ellipsis）表示必填；新版 FastAPI 中 `Query()`、`Field()` 省略默认值也等于必填
  - 给默认值即为选填，如 `Query(0, ...)`、`Field(default="黑马出版社", ...)`
  - 注意：`Path` 写在 `= ` 后面，不能有默认值以外的东西；路径参数默认就是必填
- 自动推断：`int/str/float/bool` 且不在路径模板里 → 自动当 Query 参数；Pydantic 模型参数 → 自动从请求体 JSON 解析（通常配 POST/PUT）

### 三个注解的代码示例

```python
# Path：路径参数校验（ge=大于等于，le=小于等于）
@app.get("/book_path/{id}")
async def get_book_path(id: int = Path(..., title="书籍id", ge=1, le=1000)):
    return {"book_id": id}

# Query：查询参数校验（skip 默认 0，limit 默认 10）
@app.get("/news/news_list")
async def get_news_list(
    skip: int = Query(0, description="跳过的记录数", ge=0, lt=100),
    limit: int = Query(10, description="返回的记录数", ge=1, le=100),
):
    return {"skip": skip, "limit": limit}

# Field：请求体校验（Pydantic BaseModel 字段）
class User(BaseModel):
    username: str = Field(default="张三", min_length=2, max_length=20)
    password: str = Field(..., min_length=6, max_length=100)

@app.post("/register")
async def register(user: User):
    return user
```

### 踩坑记录

- **路由顺序**：`/news/news_list` 必须写在 `/news/{id}` 之前，否则先匹配到 `{id}`，把 `news_list` 当 int 解析失败 → 422 `Input should be a valid integer`
- **同形状动态路由**：`/news/{id}` 和 `/news/{name}` 不能共存，FastAPI 按定义顺序匹配，前者匹配一切，后者永远不会命中；应改为 `/news/id/{id}` 和 `/news/name/{name}`
- `Query`/`Field` 不写默认值 = 必填，不需要强制写 `...`（写了等价）
