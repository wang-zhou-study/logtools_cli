# Log Tools

一个基于 Python 的命令行日志工具（CLI），
用于查看、筛选和分析日志文件内容。

该项目以可安装的 CLI 工具形式运行，支持子命令、配置兜底和版本管理。

---

## 功能特性

- 查看日志文件内容
- 按关键词筛选日志（不区分大小写）
- 统计日志行数
- 可选显示日志首行和末行（--detail）
- 支持配置文件指定默认日志路径
- 提供标准 CLI 帮助与版本信息

---

## 使用方式

### 查看帮助

```bash
logtools --help
```

## 使用方式

### 查看帮助
```bash
logtools -h
```

### 查看日志

```bash
logtools view log.txt
```

### 按关键词查看
```bash
logtools view log.txt --keyword 跑步
```

### 分析日志
```bash
logtools analyze log.txt 
```

### 显示详细分析
```bash
logtools analyze log.txt --detail
```

### 统计行数
```bash
logtools count log.txt 
```

## 项目结构

```text
cli_tools/
├── logtools/
│   ├── __init__.py
│   ├── cli.py
│   ├── view_log.py
│   ├── analyze_log.py
│   ├── count_log.py
│   ├── config_loader.py
│   └── config.json
├── README.md
├── CHANGELOG.md
└── pyproject.toml
```

## 技术要点
- Python argparse 构建命令行工具
- 文件读写与字符串处理
- 模块化设计
- CLI 命令分发模式

## 项目状态
当前为功能稳定版本，后续可扩展为多的日志分析能力