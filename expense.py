"""cli-expense — 命令行记账工具（v0 骨架）。

Day 2：读取命令行参数，打印欢迎语与版本号。
"""

import argparse
import sys

__version__ = "0.0.1"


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
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    print(f"欢迎使用 cli-expense v{__version__}！输入 --help 查看用法。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
