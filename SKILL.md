---
name: document-to-markdown
description: 将 PDF、Word、PowerPoint、Excel、HTML、图片及其他 MarkItDown 支持的本地文档转换为 Markdown。适用于用户要求“转 Markdown”“提取文档内容”“把文件整理成 md”，或需要先将附件转换为可读文本的场景。
---

# document-to-markdown

## 技能用途

使用 MarkItDown 将本地文档转换为 Markdown 文件。

适用场景包括但不限于：

- 将 PDF、DOCX、PPTX、XLSX、HTML 等文件转换为 Markdown；
- 从本地文档中提取结构化文本；
- 为后续总结、检索、翻译或归档准备 Markdown；
- 将附件内容整理成 `.md` 文件。

本技能只处理文档到 Markdown 的转换，不主动总结、翻译、改写或补全文档内容。

---

## 核心原则

1. 优先使用 `scripts/convert.py` 完成转换。
2. 默认在源文件旁生成同名 `.md` 文件。
3. 不主动总结、翻译或改写文档内容。
4. 尽量保留标题、列表、表格、链接和代码块结构。
5. 转换失败时，必须明确说明失败原因，不得假装转换成功。
6. 不在运行时自动安装依赖。
7. 不覆盖已有文件，除非用户明确允许。

---

## 命令

默认输出到源文件旁的同名 `.md`：

```bash
python scripts/convert.py <input-file>
```

指定输出位置：

```bash
python scripts/convert.py <input-file> --output <output-file>
```

允许覆盖已有输出：

```bash
python scripts/convert.py <input-file> --output <output-file> --force
```

---

## 执行流程

1. 确认用户提供了本地输入文件路径。
2. 运行 `scripts/convert.py`，必要时传入 `--output` 或 `--force`。
3. 检查命令退出码和终端输出。
4. 转换成功后，告知用户输入文件、输出文件和是否有转换警告。
5. 如转换失败，直接说明脚本返回的失败原因。

---

## 输出说明

转换成功后，应告知：

- 输入文件；
- 输出文件；
- 是否存在转换警告；
- 可能无法完整保留的内容，例如复杂排版、扫描页面、嵌入对象、页眉页脚、文本框或多栏排版。

---

## 限制

- 扫描版 PDF 不保证能够提取文字。
- 复杂表格、页眉页脚、文本框和多栏排版可能出现结构损失。
- 图片中的文字是否可识别取决于 MarkItDown 当前安装的依赖和能力。
- 转换 Markdown 不等同于原始版式复刻。

---

## 依赖

脚本依赖 Python 包 `markitdown`。不要在运行时自动安装依赖；如环境缺少依赖，应提示用户安装：

```bash
pip install "markitdown[all]"
```
