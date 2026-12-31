# 本地 RAG 知识库问答系统

一个基于 Ollama 的本地 RAG（检索增强生成）问答系统。支持多格式文档加载、向量化检索与大模型生成，全程本地部署，无需调用云端 API。

## 功能特性

- **多格式文档加载**：支持 `txt` / `docx` / `pdf`
- **文本切块**：滑动窗口切分，支持 overlap
- **向量化**：`nomic-embed-text`（本地 Ollama）
- **相似度检索**：余弦相似度 Top-K
- **生成回答**：`qwen2.5:7b`（本地 Ollama），RAG 提示词约束防止模型编造

## 技术栈

- Python 3
- Ollama（nomic-embed-text + qwen2.5:7b）
- numpy / requests / PyMuPDF / python-docx

## 模块结构

| 模块 | 职责 |
|------|------|
| `load_docs.py` | 文档加载（txt/docx/pdf） |
| `chunker.py` | 文本切块 |
| `embedder.py` | 文本向量化 |
| `retriever.py` | 建索引 + 余弦相似度检索 |
| `generator.py` | 调用大模型生成回答 |
| `rag.py` | 主流程串联 |

## 快速开始

### 1. 安装依赖

```bash
pip install requests numpy pymupdf python-docx
```

### 2. 安装 Ollama 并拉取模型

从 [ollama.com](https://ollama.com) 下载安装 Ollama，然后：

```bash
ollama pull nomic-embed-text
ollama pull qwen2.5:7b
```

### 3. 准备文档

将文档放入 `docs/` 目录（支持 txt / docx / pdf）。

### 4. 运行

```bash
python rag.py
```

输入问题后，系统会自动完成：文档加载 → 切块 → 向量化 → 检索 → 生成。

## 效果示例

```
共读取 3 个文档，切出 11 个块。

请输入问题: 文章描写的是什么场景？

===答案===
文章描写的是月夜下的场景，具体包括月色、清凉的风、记忆和故事等元素。
```

## 工作流程

```
load_docs（加载文档）
   → chunker（切块）
   → embedder（向量化）
   → retriever（建索引 + 余弦检索 Top-K）
   → generator（拼接 prompt + 大模型生成）
```
