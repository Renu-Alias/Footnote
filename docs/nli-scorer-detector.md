# NLIScorer & Detector

Two layers in `src/detection/`: the scorer wraps the model, the detector turns scores into verdicts.

## NLIScorer — model wrapper

Scores a `(premise, hypothesis)` pair as **entailment / neutral / contradiction**.

```python
class NLIScorer:
    def score(self, premises: list[str], hypotheses: list[str]) -> list[dict]:
        # -> [{"entailment": 0.02, "neutral": 0.11, "contradiction": 0.87}, ...]
```

Handles tokenization, batching, softmax, label ordering (`model.config.id2label`), and the ~512-token limit. Knows nothing about sentences or thresholds.

## Detector — orchestrator

Given a full answer + retrieved chunks, returns one verdict per sentence.

```python
class Detector:
    def check(self, answer: str, retrieved_chunks: list[str]) -> list[SentenceVerdict]:
        # -> label + entailment score + best supporting chunk/span
```

Steps: segment → score each sentence against each chunk → aggregate (e.g. max entailment) → threshold → attach evidence.

## How they fit

```
answer + retrieved_chunks
        │
        ▼
  Detector.check()     ← strategy: split, loop, aggregate, threshold
        │ calls per (sentence, chunk)
        ▼
  NLIScorer.score()    ← pure NLI: inputs → 3 probabilities
        │
        ▼
  list[SentenceVerdict]
```

## Quick example

Answer: `"The warranty lasts 2 years. Returns are free within 30 days."`
Chunks: A = warranty **5 years**; B = returns free within **30 days**.

| Sentence | Best score | Verdict |
|---|---|---|
| warranty lasts 2 years | contradiction 0.88 vs A | unsupported (evidence A) |
| returns free within 30 days | entailment 0.95 vs B | supported (evidence B) |

## Why split them

- **Swap models** (deberta / bart / roberta) by changing only `NLIScorer`.
- **Swap strategy** (per-chunk max, top-k concat, sliding windows) by changing only `Detector`.
- **Test in isolation** and reuse `Detector.check()` for the eval runner and the "paste your own answer + context" mode.
