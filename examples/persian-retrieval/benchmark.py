import argparse
import json
import re
import time
from pathlib import Path

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer


def normalize(text):
    return text.translate(str.maketrans("يك", "یک")).replace("\u200c", " ")


def tokens(text):
    return re.findall(r"\w+", normalize(text).lower())


def rank(scores):
    return sorted(range(len(scores)), key=lambda i: (-float(scores[i]), i))


def rrf(*rankings, k=60):
    scores = np.zeros(len(rankings[0]))
    for ranking in rankings:
        for position, index in enumerate(ranking, 1):
            scores[index] += 1 / (k + position)
    return rank(scores)


def metrics(ranking, relevant):
    return (len(set(ranking[:5]) & relevant) / len(relevant),
            next((1 / i for i, d in enumerate(ranking[:10], 1)
                  if d in relevant), 0.0))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("data.json"))
    parser.add_argument("--model", default="BAAI/bge-m3")
    parser.add_argument("--revision", default=None)
    parser.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be positive")
    data = json.loads(args.data.read_text(encoding="utf-8"))
    ids, docs = zip(*data["documents"])
    assert len(set(ids)) == len(ids)
    assert data["queries"] and all(q[2] and set(q[2]) <= set(ids) for q in data["queries"])
    start = time.perf_counter()
    bm = BM25Okapi([tokens(d) for d in docs])
    bm_index_ms = (time.perf_counter() - start) * 1000
    model = SentenceTransformer(args.model, revision=args.revision, device="cpu")
    start = time.perf_counter()
    embeddings = model.encode([normalize(d) for d in docs], normalize_embeddings=True)
    dense_index_ms = (time.perf_counter() - start) * 1000

    def lexical(q):
        return rank(bm.get_scores(tokens(q)))

    def semantic(q):
        vector = model.encode(normalize(q), normalize_embeddings=True)
        return rank(embeddings @ vector)

    methods = {"bm25": lexical, "dense": semantic,
               "hybrid": lambda q: rrf(lexical(q), semantic(q))}
    results = {}
    for name, retrieve in methods.items():
        retrieve(data["queries"][0][1])  # warm-up
        quality, latency, details = [], [], []
        for qid, query, relevant in data["queries"]:
            for _ in range(args.repeats):
                start = time.perf_counter()
                ranking = retrieve(query)
                latency.append((time.perf_counter() - start) * 1000)
            ordered = [ids[i] for i in ranking]
            recall, mrr = metrics(ordered, set(relevant))
            quality.append((recall, mrr))
            details.append({"query": qid, "ranking": ordered, "recall@5": recall, "mrr@10": mrr})
        results[name] = {"recall@5": float(np.mean(quality, axis=0)[0]),
                         "mrr@10": float(np.mean(quality, axis=0)[1]),
                         "p50_ms": float(np.percentile(latency, 50)),
                         "p95_ms": float(np.percentile(latency, 95)),
                         "queries": details}
    print(json.dumps({"model": args.model, "revision": args.revision,
                      "documents": len(docs), "queries": len(data["queries"]),
                      "index_ms": {"bm25": bm_index_ms, "dense": dense_index_ms},
                      "results": results}, indent=2))


if __name__ == "__main__":
    main()
