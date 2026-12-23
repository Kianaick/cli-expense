"""数据存储：JSON 文件读写（Day 4 简版；Day 8 再升级为原子写 + 异常处理）。"""

import json
from pathlib import Path

DATA_FILE = Path("data") / "expenses.json"


def load_expenses() -> list[dict]:
    """读取全部支出记录；文件不存在时返回空列表。"""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_expenses(expenses: list[dict]) -> None:
    """把全部支出记录写回 JSON 文件（ensure_ascii=False 保留中文）。"""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)
        f.write("\n")
