# Log Tools

一个用于练习 Python 文件读写和命令行工具设计的简易日志工具集。

该项目以 CLI（Command Line Interface）的形式运行，
支持查看、筛选和分析日志文件内容。

---

## 功能

- 查看日志内容
- 按关键词筛选日志（不区分大小写）
- 分析日志行数和字符数
- 查看日志首行和末行

---

## 使用方式

### 查看日志

```bash
python main.py view log.txt
```

### 按关键词查看
```bash
python main.py view log.txt --keyword good
```

### 分析日志
```bash
python main.py analyze log.txt 
```

### 显示详细分析
```bash
python main.py analyze log.txt --detail
```

### 统计行数
```bash
python main.py count log.txt 
```

## 项目结构

```text
log_tools/
├── main.py
├── view_log.py
├── analyze_log.py
├── count_log.py
├── log.txt
└── README.md
```

## 技术要点
- Python argparse 构建命令行工具
- 文件读写与字符串处理
- 模块化设计
- CLI 命令分发模式

## 项目状态
当前为功能稳定版本，后续可扩展为完整的日志工具集。