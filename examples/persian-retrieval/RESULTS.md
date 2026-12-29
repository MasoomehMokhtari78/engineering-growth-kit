# Smoke benchmark results

Source: [GitHub Actions run 52462674873](https://github.com/MasoomehMokhtari78/engineering-growth-kit/actions/runs/52462674873), 2026-12-29.

12 synthetic documents, 8 queries, CPU, 3 timing repetitions per query.

| Method | Recall@5 | MRR@10 | P50 (ms) | P95 (ms) |
|---|---:|---:|---:|---:|
| BM25 | 0.875 | 0.640625 | 0.0341 | 0.0452 |
| BGE-M3 dense | 1.0 | 0.9375 | 110.735 | 125.966 |
| Hybrid RRF | 1.0 | 0.9375 | 109.869 | 114.760 |

Dense improved MRR by 0.296875 over the basic lexical baseline. Hybrid did not improve quality on this fixture. Timing differences between dense and hybrid are not evidence of a speedup.

Limitations: tiny synthetic corpus, single relevant document per query, basic tokenization, arbitrary tie ordering, sequential timings, unpinned model revision, no memory measurements. These results validate execution, not general retrieval quality.

Next: independent Persian retrieval corpus, stronger lexical baseline, multilingual E5-small with query/passage prefixes, pinned model revisions, repeated timing and peak process memory. Report dataset license and sampling protocol before running.
