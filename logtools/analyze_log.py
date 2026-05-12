import os
import logging
import sys



def analyze_log(file_path, detail=False):

    logging.info("开始分析日志")

    if not file_path:
        logging.error("未指定文件")
        sys.exit(1)

    if not os.path.exists(file_path):
        logging.error(f"文件不存在：{file_path}")
        sys.exit(1)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        total_lines = len(lines)
        total_chars = sum(len(line) for line in lines)
        logging.debug(f"读取到{total_lines}行")

        print("====== 日志分析 ======")
        print("总行数：", total_lines)
        print("总字符数：", total_chars)

        if detail and lines:
            print("------ 详情 ------")
            print("第一行：", lines[0].strip())
            print("最后一行：", lines[-1].strip())

    except Exception as e:
        logging.error(f"读取失败：{e}")
        sys.exit(1)