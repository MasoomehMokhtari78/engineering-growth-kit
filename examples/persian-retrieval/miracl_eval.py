import json
import random
import resource
import time
import unicodedata
import numpy as np
from datasets import load_dataset
from huggingface_hub import HfApi
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from benchmark import tokens, rank, rrf, metrics

def improved(text):
    text = unicodedata.normalize("NFKC", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return tokens(text.replace("ـ", ""))

def main():
    api = HfApi()
    revision = api.dataset_info("miracl/miracl").sha
    ds = load_dataset("miracl/miracl", "fa", split="dev", revision=revision, trust_remote_code=True)
    rows = [r for r in ds if r["positive_passages"] and r["negative_passages"]]
    rows.sort(key=lambda r: r["query_id"])
    rows = random.Random(42).sample(rows, min(100, len(rows)))
    cases = []
    for row in rows:
        positive = {p["docid"] for p in row["positive_passages"]}
        pool = {p["docid"]: p["title"] + " " + p["text"] for p in row["positive_passages"] + row["negative_passages"]}
        ids = sorted(pool)
        cases.append((row["query_id"], row["query"], ids, [pool[i] for i in ids], positive))
    results = {}
    rankings = {}
    def evaluate(name, prepare, search):
        quality, times, index_times = [], [], []
        rankings[name] = []
        for qid, query, ids, docs, relevant in cases:
            start = time.perf_counter()
            index = prepare(docs)
            index_times.append((time.perf_counter()-start)*1000)
            start = time.perf_counter()
            order = search(index, query)
            times.append((time.perf_counter()-start)*1000)
            rankings[name].append(order)
            quality.append(metrics([ids[i] for i in order], relevant))
        results[name] = dict(recall5=float(np.mean(quality,axis=0)[0]), mrr10=float(np.mean(quality,axis=0)[1]), p50_ms=float(np.median(times)), p95_ms=float(np.percentile(times,95)), index_total_ms=sum(index_times), process_peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    for name, tokenizer in [("bm25",tokens),("bm25_normalized",improved)]:
        evaluate(name, lambda docs: BM25Okapi([tokenizer(d) for d in docs]), lambda index,q: rank(index.get_scores(tokenizer(q))))
    revisions = {}
    for name, model_id in [("bge","BAAI/bge-m3"),("e5","intfloat/multilingual-e5-small")]:
        revisions[model_id] = api.model_info(model_id).sha
        model = SentenceTransformer(model_id, revision=revisions[model_id], device="cpu")
        model.max_seq_length = 256
        dp, qp = ("passage: ","query: ") if name=="e5" else ("","")
        model.encode(qp+"آزمایش", normalize_embeddings=True)
        evaluate(name, lambda docs: model.encode([dp+d for d in docs], normalize_embeddings=True, show_progress_bar=False), lambda index,q: rank(index @ model.encode(qp+q, normalize_embeddings=True, show_progress_bar=False)))
        del model
    quality = [metrics([ids[i] for i in rrf(a,b)], relevant) for (_,_,ids,_,relevant),a,b in zip(cases,rankings["bm25_normalized"],rankings["bge"])]
    results["hybrid"] = dict(recall5=float(np.mean(quality,axis=0)[0]),mrr10=float(np.mean(quality,axis=0)[1]))
    print(json.dumps(dict(protocol="judged candidate reranking, not full corpus retrieval", dataset_revision=revision, model_revisions=revisions, seed=42, query_ids=[c[0] for c in cases], results=results),indent=2))

if __name__ == "__main__":
    main()
