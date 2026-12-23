# cli-expense

一个命令行记账工具（Python），用于记录和查看日常支出。

> 个人学习项目：从零搭建，并逐步演进为带测试、数据库和 Web API 的完整后端服务。

## 快速开始

需要 Python 3.12+ 和 [uv](https://docs.astral.sh/uv/)。

```bash
uv sync                                     # 创建 .venv 并安装依赖
uv run python -m expense add 12.5 餐饮 午饭    # 记一笔：金额 分类 [备注]
uv run python -m expense list               # 列出所有记录
uv run python -m expense --help             # 查看用法
uv run python -m expense --version          # 查看版本
```

数据保存在 `data/expenses.json`（运行时数据，不进 git）。

## 测试方案

手测用例（在项目根目录执行）：

| # | 命令 | 预期结果 |
|---|---|---|
| 1 | `uv run python -m expense add 12.5 餐饮 午饭` | 打印「已记一笔…」；`data/expenses.json` 新增 `{"amount": 12.5, "category": "餐饮", "note": "午饭"}` |
| 2 | `uv run python -m expense list` | 按序号打印出全部记录（金额、分类、备注） |
| 3 | `uv run python -m expense add -5 餐饮 负数` | 报错「金额必须为正数」（退出码 2），`data/expenses.json` 不变 |
| 4 | `uv run python -m expense add abc 餐饮 非数字` | argparse 报错 `invalid float value: 'abc'`（退出码 2），文件不变 |
| 5 | `uv run python -m expense add 30 交通` | 备注可省略，写入的 `"note"` 为 `""` |
| 6 | `uv run python -m expense --help` | 列出 `add` / `list` 子命令用法 |

另外每次提交前跑 `uv run ruff check .`，要求 0 错误。

## 项目结构

```text
expense/
  __init__.py   # 包标识 + 版本号
  __main__.py   # python -m expense 入口
  cli.py        # 命令行层：argparse 子命令 add / list + 校验 + 分派
  models.py     # 数据模型（骨架，Day 7 填 Expense）
  storage.py    # 存储层：load_expenses() / save_expenses()（JSON）
data/
  expenses.json # 支出数据（运行时生成，不进 git）
```

## 路线图

- [ ] **v0**：`argparse` 子命令 `add` / `list` + JSON 存储 + README（W1）
- [ ] **v1**：`dataclass` / `typing`、`update` / `delete` / `report`、pytest ≥15 用例（W2）
- [ ] **v1.2**：`rate` 汇率命令（httpx，超时 / 重试 / 缓存）（W3）
- [ ] **v2**：迁移 SQLite / SQLAlchemy（W4）
- [ ] **后端服务**：FastAPI + PostgreSQL + Redis + SSE 流式 + 鉴权 + 限流 + Docker Compose + 压测（W5–W12）

## 状态

🚧 开发中（v0）
