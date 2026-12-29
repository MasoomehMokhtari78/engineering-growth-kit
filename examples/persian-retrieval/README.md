# Persian retrieval: choose with evidence

**Question:** Does dense or hybrid retrieval justify its extra complexity over BM25?

This example compares BM25, BGE-M3 dense cosine retrieval, and reciprocal rank fusion (RRF, k=60). No generation, paid API or vector database is required.

## Run

Use Python 3.11 or 3.12 in a virtual environment. The first run downloads the model and needs internet access and sufficient RAM/disk space.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python benchmark.py > results.json
```

Use --data to supply another dataset with the same schema, and --revision to pin a model commit for reproducibility.

## Engineering workflow

1. Before running, predict which queries each approach will handle well and why.
2. Compare Recall@5, MRR@10, warm query P50/P95 latency and indexing time. Model loading is excluded; hybrid latency includes both retrieval paths.
3. Inspect per-query failures, including paraphrases and exact matches.
4. Choose a method based on a stated quality and latency requirement, not the highest score alone.
5. Record the decision, hardware, package versions, model revision and limitations. Ask your coding agent to challenge the decision.

## Scope and limitations

The included 12 documents and eight queries are synthetic Persian support examples, with manually assigned relevance. They are a smoke-test fixture, not a representative benchmark. Full rankings and exact dense search are intentional for this tiny corpus. No claims about production performance, monetary cost, or vector database scalability follow from this experiment. Before publication, evaluate on a larger independently labeled corpus and report memory and storage costs.

**Status:** implementation prepared; results not yet measured.
