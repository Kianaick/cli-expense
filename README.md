# cli-expense

一个命令行记账工具（Python），用于记录和查看日常支出。

> 个人学习项目：从零搭建，并逐步演进为带测试、数据库和 Web API 的完整后端服务。

## 快速开始

需要 Python 3.12+ 和 [uv](https://docs.astral.sh/uv/)。

```bash
uv sync                       # 创建 .venv 并安装依赖
uv run python -m expense --help      # 查看用法
uv run python -m expense --version   # 查看版本
uv run python -m expense             # 打印欢迎语
```

## 项目结构

```text
expense/
  __init__.py   # 包标识 + 版本号
  __main__.py   # python -m expense 入口
  cli.py        # 命令行参数解析
  models.py     # 数据模型（骨架，Day 7 填 Expense）
  storage.py    # 数据存储（骨架，Day 8 填 load/save）
```

## 路线图

- [ ] **v0**：`argparse` 子命令 `add` / `list` + JSON 存储 + README（W1）
- [ ] **v1**：`dataclass` / `typing`、`update` / `delete` / `report`、pytest ≥15 用例（W2）
- [ ] **v1.2**：`rate` 汇率命令（httpx，超时 / 重试 / 缓存）（W3）
- [ ] **v2**：迁移 SQLite / SQLAlchemy（W4）
- [ ] **后端服务**：FastAPI + PostgreSQL + Redis + SSE 流式 + 鉴权 + 限流 + Docker Compose + 压测（W5–W12）

## 状态

🚧 开发中（v0）
