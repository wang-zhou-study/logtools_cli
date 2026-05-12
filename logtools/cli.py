"""
Log Tools CLI
提供查看、筛选和分析日志文件的命令行工具
"""

import argparse
from logtools import __version__
from logtools.config_loader import load_config
from logtools.view_log import view_log
from logtools.analyze_log import analyze_log
from logtools.count_log import count_log
from logtools.logger import setup_logger   

def handle_view(args):
    config = load_config()
    file_path = args.file if args.file else config.get("default_log_file")
    view_log(file_path, args.keyword)


def handle_analyze(args):
    config = load_config()
    file_path = args.file if args.file else config.get("default_log_file")
    analyze_log(file_path, args.detail)


def handle_count(args):
    config = load_config()
    file_path = args.file if args.file else config.get("default_log_file")
    count_log(file_path)


def main():
    parser = argparse.ArgumentParser(
        prog="logtools",
        description="Log Tools - 简易日志工具集",
        epilog=(
            "示例：\n"
            "  logtools view log.txt\n"
            "  logtools view log.txt --keyword 跑步\n"
            "  logtools analyze log.txt --detail\n"
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"logtools {__version__}"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        help="可用命令",
        required=True
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="显示调试日志"
    )

    # view 命令
    view_parser = subparsers.add_parser(
        "view",
        help="查看日志内容",
        description="查看日志文件，可按关键词筛选",
        epilog=(
            "示例：\n"
            "   logtools view log.txt\n"
            "   logtools view log.txt --keyword 学习"
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )
    view_parser.add_argument("file", nargs="?", help="日志文件路径")
    view_parser.add_argument("--keyword", help="关键词筛选", default=None)
    view_parser.set_defaults(func=handle_view)

    # analyze 命令
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="分析日志文件",
        description="统计日志行数、字符数",
        epilog=(
            "示例：\n"
            "  logtools analyze log.txt\n"
            "  logtools analyze log.txt --detail"
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )
    analyze_parser.add_argument("file", nargs="?", help="日志文件路径")
    analyze_parser.add_argument(
        "--detail", help="显示首行和末行", action="store_true"
    )
    analyze_parser.set_defaults(func=handle_analyze)

    # count 命令
    count_parser = subparsers.add_parser(
        "count", 
        help="统计行数", 
        description="仅统计日志文件行数",
        epilog="示例：\n logtools count log.txt",
        formatter_class=argparse.RawTextHelpFormatter
        )
    count_parser.add_argument("file", nargs="?", help="日志文件路径")
    count_parser.set_defaults(func=handle_count)

    args = parser.parse_args()
    setup_logger(args.verbose)
    

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()


