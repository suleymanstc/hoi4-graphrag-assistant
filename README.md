# HOI4 GraphRAG Assistant

A question-answering assistant for Hearts of Iron IV game data, built on a knowledge graph and hybrid retrieval.

## Overview

Hearts of Iron IV defines its focus trees, technologies, units and events in thousands of script files.
This project parses those files into structured data, builds a knowledge graph from them, and answers
natural-language questions with a GraphRAG pipeline. A main goal is to train and evaluate my own
retrieval model, using hard negatives mined from the graph.

## Pipeline

- **Parser:** game script files → structured JSON
- **Knowledge graph:** entities and relations in networkx
- **Hybrid retrieval:** BM25 + dense vectors (pgvector)
- **Embedding model:** fine-tuned with hard negatives from the graph
- **Reranker:** reorders retrieved candidates
- **Agent:** tool-calling LLM that queries the graph and the retriever
- **Serving:** FastAPI + Docker
- **Evaluation:** automatic evaluation in CI

## Roadmap

- [ ] v0.1: Parser and JSON export
- [ ] v0.2: Knowledge graph
- [ ] v0.3: Hybrid RAG baseline
- [ ] v0.4: Evaluation set and metrics
- [ ] v0.5: Fine-tuned embedding model + results table

## Data

Game files are **not** included in this repository. Hearts of Iron IV and its files are the property
of Paradox Interactive. To run the pipeline you need your own copy of the game; place the required
files under `data/raw/` (ignored by git).

## Setup

Coming soon.