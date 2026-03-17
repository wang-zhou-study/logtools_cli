import os

def analyze_log(file_path, detail=False):
    if not os.path.exists(file_path):
        print("日志文件不存在")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print("====== 日志分析 ======")
    print("总行数：", len(lines))
    print("总字符数：", sum(len(line) for line in lines))

    if detail and lines:
        print("------ 详情 ------")
        print("第一行：", lines[0].strip())
        print("最后一行：", lines[-1].strip())