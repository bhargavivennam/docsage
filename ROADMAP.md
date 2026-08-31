# DocSage roadmap (condensed)

Full curriculum with per-phase details, resources, and interview questions:
[DocSage Curriculum](https://claude.ai/code/artifact/52631311-4474-4eee-9ddb-c70a94806ddb)

| Phase | Time | Build | Proves |
|---|---|---|---|
| 0 · Setup | one evening | public repo, venv, `ollama pull nomic-embed-text`, corpus locked | professional setup |
| 1 · ML foundations | week 1 | cosine/dot/top-k by hand · TF-IDF search engine · issue classifier (TF-IDF + logistic regression) with honest metrics | precision/recall, splits, baselines |
| 2 · Inside the transformer | week 2 (timeboxed) | tiny GPT typed from scratch (Karpathy), trained on issue titles via PyTorch MPS | attention, tokens, why hallucination |
| 3 · Retrieval | week 3 | ingestion + chunking · NumPy vector index · BM25 · hybrid (RRF) · golden set with recall@5 / MRR · FAISS swap | how retrieval works and is measured |
| 4 · RAG | week 4 | retrieve → rerank → cited answer · refusal rule · JSONL logging of every request | grounding, reranking, observability |
| 5 · Eval harness | week 5 | 120 mined questions · LLM judge validated vs 30 human labels · experiments.csv · CI regression gate | **the differentiator** |
| 6 · Agent + ship | week 6 | tool-using agent loop · FastAPI + SSE · React chat UI · Docker · free-tier deploy · traces | production LLM engineering |
| 7 · Fine-tune | weeks 7–8 | distill 1k answers → LoRA a 3B model on free Colab → 3-way cost/quality table via my own evals | prompt vs RAG vs fine-tune, with data |
| 8 · Story | final weekend | final README, writeup, resume bullets with real numbers, mock interview | it lands with recruiters |

## Working loop (every phase)

1. Read the phase card; do its listed watching/reading (timeboxed).
2. Tell Claude **`start phase N`** → specs + tests land in the repo, concepts get explained.
3. Implement until checks pass. Stuck >30 min → ask (hints first, answers second).
4. Tell Claude **`review phase N`** → staff-engineer-style review.
5. Short quiz on the phase's interview questions. Pass → commit, check the box, next phase.

**The one rule:** Claude never writes the implementation. Specs, tests, reviews, explanations — yes.
The code that makes tests pass is mine.
