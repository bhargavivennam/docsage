# DocSage

An AI support engineer for [Electron](https://github.com/electron/electron) — it answers real developer
questions from the official docs and thousands of closed GitHub issues, with citations — built from
scratch as a ground-up AI-engineering learning project.

> **Why:** I ship an Electron app, and I kept hitting problems (code signing, keychain storage,
> always-on-top windows) whose answers were buried in old GitHub issues. This is the support engineer
> I wished I had — and my path from "I can call an LLM API" to "I can build, evaluate, serve, and
> fine-tune an AI system."
>
> *(Rewrite this thesis in your own words — that's part of Phase 0.)*

**Full curriculum:** [DocSage Curriculum](https://claude.ai/code/artifact/52631311-4474-4eee-9ddb-c70a94806ddb) · condensed version in [ROADMAP.md](ROADMAP.md)

## Progress

- [ ] **Phase 0** — Setup: repo public, environment working, corpus locked
- [ ] **Phase 1** — Classical ML foundations: vectors by hand, TF-IDF search, issue classifier
- [ ] **Phase 2** — Inside the transformer: train a tiny GPT on my own machine
- [ ] **Phase 3** — Retrieval from first principles: ingestion, hand-built vector index, BM25, hybrid + metrics
- [ ] **Phase 4** — RAG with citations: retrieve → rerank → grounded answer, logged
- [ ] **Phase 5** — The eval harness: 120 real questions, validated LLM judge, CI regression gate
- [ ] **Phase 6** — Agent, API, ship: tool use, FastAPI + SSE, Docker, public demo
- [ ] **Phase 7** — Fine-tune & compare: distill → LoRA a 3B model → cost/quality showdown
- [ ] **Phase 8** — Tell the story: final README, writeup, resume bullets, mock interview

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# start here — it will print your TODO list:
python phases/01_foundations/exercise_1_vectors.py
```

## Layout

```
phases/01_foundations/   Week 1 — vectors, TF-IDF search, issue classifier
data/                    fetched corpora (git-ignored)
```

More directories appear as phases begin (`phases/02_tinygpt/`, `docsage/` package from Phase 3, …).

## How this was built

All implementation code in this repo is written by me. An AI mentor (Claude) writes the exercise
specs and tests, reviews my code like a senior engineer, and quizzes me after each phase — but never
writes the implementations. The commit history is the learning log.
