"""命令行入口：参数解析与输出。"""

import argparse

from . import __version__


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
    raise SystemExit(main())
