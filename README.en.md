# document-to-markdown

[简体中文](./README.md) | English

A Codex skill and helper script that uses MarkItDown to convert local documents into Markdown.

## Install in Codex

Option 1: install this skill directly from a Codex conversation:

```text
$skill-installer https://github.com/kuliantnt/document-to-markdown
```

Option 2: install it into Codex with `npx skills`:

```bash
npx skills add kuliantnt/document-to-markdown -a codex
```

Global install:

```bash
npx skills add kuliantnt/document-to-markdown -g -a codex
```

List the skills available in this repository:

```bash
npx skills add kuliantnt/document-to-markdown --list
```

After installation, restart Codex to load the new skill.

## Use in Codex

In a Codex conversation, explicitly mention this skill and provide the local input file path.

Example:

```text
Use the document-to-markdown skill to convert ./docs/example.pdf to Markdown.
```

Specify an output file:

```text
Use the document-to-markdown skill to convert ./docs/example.docx to ./output/example.md.
```

This project is meant for tasks such as:

- converting PDF, Word, PowerPoint, Excel, HTML, and other supported files to Markdown
- extracting structured text from local documents
- preparing Markdown for later summarization, search, translation, or archiving
- organizing attachment content into `.md` files

The tool is intentionally narrow in scope. It only:

- reads a local input file
- calls MarkItDown to convert it to Markdown
- writes a same-name `.md` file next to the source by default
- refuses to overwrite existing output files unless `--force` is explicit

It does not summarize, translate, rewrite, perform OCR fallback, run batch workflows, or install dependencies automatically.

## What Is Included

- [`SKILL.md`](./SKILL.md): the Codex skill definition and operating rules
- [`scripts/convert.py`](./scripts/convert.py): the Python CLI for single-file conversion

## Requirements

- Python 3
- `markitdown`

Recommended install:

```bash
pip install "markitdown[all]"
```

If you only need a smaller set of formats, install a narrower MarkItDown dependency set as appropriate.

## CLI Usage

Write a same-name `.md` file next to the source:

```bash
python scripts/convert.py input.pdf
```

Specify an output path:

```bash
python scripts/convert.py input.docx --output output.md
```

Allow overwriting an existing output file:

```bash
python scripts/convert.py input.pptx --output output.md --force
```

## Core Behavior

- Does not overwrite existing files by default
- Returns a non-zero exit code on conversion failure
- Treats empty extracted content as a failure
- Reports missing `markitdown` without installing it automatically
- Prints the input file, output file, and manual review reminder on success

## Known Limitations

- Scanned PDFs may not yield extractable text
- Complex tables, headers, footers, text boxes, and multi-column layouts may lose structure
- Text extraction from images depends on the currently installed MarkItDown dependencies and capabilities
- Markdown conversion is not a pixel-perfect reproduction of the original layout
