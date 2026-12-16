# VeriAc build log

## 2026-12-15 — Step 0.1: setup and sources
- Project: VeriAc, a claim checker that verifies statements against documents.
- Documents: 3 speech model reports, 1 document-parsing report, 1 embedding report, 1 scanned test page.
- Why these: three speech reports let VeriAc check claims that compare models, the Granite Docling report tests tables, EmbeddingGemma 2 covers a different topic, and the scanned page tests OCR.
- Problems I hit and how I fixed them: ...

## 2026-12-16 — Step 0.2: tools
- Installed Python libraries, Ollama, qwen3.5:4b and embeddinggemma-2, Docker, and Qdrant v1.20.3.
- Problems: Docker was pointing at old Docker Desktop leftovers. Fixed by switching to the default context and removing the Desktop login helper from ~/.docker/config.json.
- Qwen's thinking mode rambles on simple prompts; VeriAc will use think=False.