import os

def count_log(file_path):
    if not os.path.exists(file_path):
        print("❌ 日志文件不存在")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print("日志行数：", len(lines))