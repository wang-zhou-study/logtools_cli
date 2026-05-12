import os
import sys

def view_log(file_path, keyword=None):
    if not os.path.exists(file_path):
        print("日志文件不存在")
        return

    found = False
    with open(file_path, "r", encoding="utf-8") as f:
        for index, line in enumerate(f, start=1):
            if keyword:
                if keyword.lower() in line.lower():
                    print(f"{index}. {line.strip()}")
                    found = True
            else:
                print(f"{index}. {line.strip()}")

    if keyword and not found:
        print("未找到包含关键字的日志")