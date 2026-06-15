# document-to-markdown

简体中文 | [English](./README.en.md)

一个 Codex skill 及辅助脚本，用于调用 MarkItDown 将本地文档转换为 Markdown。

## 安装到 Codex

方式 1：在 Codex 对话中直接安装本 skill：

```text
$skill-installer https://github.com/kuliantnt/document-to-markdown
```

方式 2：通过 `npx skills` 安装到 Codex：

```bash
npx skills add kuliantnt/document-to-markdown -a codex
```

全局安装：

```bash
npx skills add kuliantnt/document-to-markdown -g -a codex
```

查看仓库中可安装的 skill：

```bash
npx skills add kuliantnt/document-to-markdown --list
```

安装完成后，重启 Codex 以加载新 skill。

## 在 Codex 中使用

在 Codex 对话中，直接点名使用本 skill，并提供本地输入文件路径即可。

示例：

```text
使用 document-to-markdown skill，把 ./docs/example.pdf 转成 Markdown。
```

指定输出文件：

```text
使用 document-to-markdown skill，把 ./docs/example.docx 转成 ./output/example.md。
```

本项目适用于以下场景：

- 将 PDF、Word、PowerPoint、Excel、HTML 等文件转换为 Markdown
- 从本地文档中提取结构化文本
- 为后续总结、检索、翻译或归档准备 Markdown
- 将附件内容整理成 `.md` 文件

该工具设计范围较为聚焦，仅做以下事情：

- 读取本地输入文件
- 调用 MarkItDown 转换为 Markdown
- 默认在源文件旁生成同名 `.md`
- 在输出文件已存在时拒绝覆盖，除非显式传入 `--force`

不做内容总结、翻译、改写、OCR fallback、批量工作流或自动依赖安装。

## 包含内容

- [`SKILL.md`](./SKILL.md)：Codex skill 定义及运行规则
- [`scripts/convert.py`](./scripts/convert.py)：用于单文件转换的 Python CLI

## 环境要求

- Python 3
- `markitdown`

推荐安装：

```bash
pip install "markitdown[all]"
```

如果只需要部分格式，可按实际需求安装更小的 MarkItDown 依赖组合。

## 命令用法

默认输出到源文件旁的同名 `.md`：

```bash
python scripts/convert.py input.pdf
```

指定输出位置：

```bash
python scripts/convert.py input.docx --output output.md
```

允许覆盖已有输出文件：

```bash
python scripts/convert.py input.pptx --output output.md --force
```

## 核心行为

- 默认不覆盖已有文件
- 转换失败时返回非零退出码
- 未提取到有效内容时视为失败
- 环境缺少 `markitdown` 时只提示安装，不自动安装
- 成功后输出输入文件、输出文件和复核提醒

## 已知限制

- 扫描版 PDF 不保证能够提取文字
- 复杂表格、页眉页脚、文本框和多栏排版可能出现结构损失
- 图片中的文字是否可识别取决于 MarkItDown 当前安装的依赖和能力
- Markdown 转换不等同于原始版式复刻
