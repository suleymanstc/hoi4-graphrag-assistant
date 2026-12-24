# HOI4 GraphRAG Assistant

A question-answering assistant for Hearts of Iron IV game data (in progress), to be built on a knowledge graph and hybrid retrieval.

## Overview

**Status:** v0.1, the parser, works. It converts all 82 national focus files of the game to JSON and
matches focuses with their in-game names and descriptions. The knowledge graph (v0.2) is next.

Hearts of Iron IV defines its focus trees, technologies, units and events in thousands of script files.
The goal is to turn them into a knowledge graph and answer natural-language questions with a GraphRAG
pipeline, including a retrieval model trained on hard negatives mined from the graph.

## Planned pipeline

- **Parser:** game script files → structured JSON (done)
- **Knowledge graph:** entities and relations in networkx
- **Hybrid retrieval:** BM25 + dense vectors (pgvector)
- **Embedding model:** fine-tuned with hard negatives from the graph
- **Reranker:** reorders retrieved candidates
- **Agent:** tool-calling LLM that queries the graph and the retriever
- **Serving:** FastAPI + Docker
- **Evaluation:** automatic evaluation in CI

## Roadmap

- [x] v0.1: Parser and JSON export
- [ ] v0.2: Knowledge graph
- [ ] v0.3: Hybrid RAG baseline
- [ ] v0.4: Evaluation set and metrics
- [ ] v0.5: Fine-tuned embedding model + results table

## Data

Game files are **not** included in this repository. Hearts of Iron IV and its files are the property
of Paradox Interactive. To parse the real files, pass the path of
your own copy of the game to `hoi4-parse`.

## Setup

Requires Python 3.12+.

```bash
git clone https://github.com/suleymanstc/hoi4-graphrag-assistant
cd hoi4-graphrag-assistant
python3 -m venv .venv && source .venv/bin/activate
pip install -e . -r requirements.txt
```

## Usage

```bash
hoi4-parse "/path/to/Hearts of Iron IV"
```

JSON files are written to `data/processed/national_focus/` (change with `--out`).

Input `cost = 10` becomes:

```json
{"key": "cost", "op": "=", "value": 10}
```

## Tests

```bash
pytest
```

The tests run without the game; the one that needs real game files is skipped if they are missing.
