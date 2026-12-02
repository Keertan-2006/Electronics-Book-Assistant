## Retrieval Evaluation

Dataset: v2

Benchmark questions: 15

| Method | Hits | Hit@5 | MRR@5 | Average latency |
|---|---:|---:|---:|---:|
| Vector only | 13/15 | 86.67% | 0.7833 | 0.017s |
| BM25 only | 12/15 | 80.00% | 0.5800 | 0.006s |
| Hybrid RRF | 14/15 | 93.33% | 0.8056 | 0.023s |
| Hybrid + Reranker | 15/15 | 100.00% | 0.7444 | 3.295s |

Hit@5 change: +13.33 percentage points.

Both baseline and improved retrieval use the same dataset and benchmark questions.

Hit@5 counts a question as successful when an annotated supporting textbook page appears among the first five retrieved chunks.

## Per-question Results

| Question | Vector | BM25 | Hybrid | Reranked |
|---|---|---|---|---|
| Q01 | HIT | MISS | HIT | HIT |
| Q02 | HIT | HIT | HIT | HIT |
| Q03 | HIT | HIT | HIT | HIT |
| Q04 | HIT | HIT | HIT | HIT |
| Q05 | MISS | HIT | MISS | HIT |
| Q06 | HIT | HIT | HIT | HIT |
| Q07 | HIT | HIT | HIT | HIT |
| Q08 | HIT | HIT | HIT | HIT |
| Q09 | HIT | HIT | HIT | HIT |
| Q10 | HIT | HIT | HIT | HIT |
| Q11 | HIT | MISS | HIT | HIT |
| Q12 | HIT | HIT | HIT | HIT |
| Q13 | HIT | HIT | HIT | HIT |
| Q14 | MISS | MISS | HIT | HIT |
| Q15 | HIT | HIT | HIT | HIT |

## Component Tests

- Calculator: PASS
- Question analyzer: PASS
- End-to-end RAG checks: 6/6