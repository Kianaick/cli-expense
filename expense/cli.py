"""命令行入口：参数解析与输出。"""

import argparse

from . import __version__
from .storage import load_expenses, save_expenses


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="expense",
        description="cli-expense — 一个简单的命令行记账工具",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add = subparsers.add_parser("add", help="添加一笔支出")
    p_add.add_argument("amount", type=float, help="金额（必须为正数）")
    p_add.add_argument("category", help="分类，如 餐饮 / 交通")
    p_add.add_argument("note", nargs="?", default="", help="备注（可选）")

    subparsers.add_parser("list", help="列出所有支出")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        if args.amount <= 0:
            parser.error("金额必须为正数")
        expenses = load_expenses()
        expenses.append({"amount": args.amount, "category": args.category, "note": args.note})
        save_expenses(expenses)
        note = args.note or "（无备注）"
        print(f"已记一笔：{args.amount} 元 | {args.category} | {note}")
        return 0

    if args.command == "list":
        expenses = load_expenses()
        if not expenses:
            print("还没有任何支出记录。")
            return 0
        for i, item in enumerate(expenses, start=1):
            print(f"{i}. {item['amount']} 元 | {item['category']} | {item['note']}")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
