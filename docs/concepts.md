# Concepts You Need Before Starting

Footnote is a sentence-level hallucination detector for RAG systems. This document lists the concepts behind each part of the pipeline, so you can learn them in the right order. Pair it with [`README.md`](../README.md) (what the project does) and [`project_plan.md`](../project_plan.md) (the week-by-week build plan).

> The repo currently contains only the planning docs. Use this guide to fill knowledge gaps before (or while) scaffolding `src/`.

---

## 1. The problem: RAG and hallucination

- **RAG (Retrieval-Augmented Generation):** retrieve relevant document chunks, then have an LLM answer using them as context. Understand the two failure points: bad retrieval vs. the generator going beyond its sources.
- **Hallucination taxonomy** used in this project: `fabricated_entity`, `wrong_number`, `contradiction`, `unsupported_inference`. You'll label data with these and report recall per type.
- **Why similarity ≠ support:** embeddings measure topical closeness. "Warranty lasts 2 years" vs. "…5 years" are near-identical vectors but contradict. This is the project's whole thesis, so be able to explain it crisply.
- Related terms worth knowing: **groundedness, faithfulness, attribution, citation/evidence**.

## 2. Natural Language Inference (NLI) — the core idea

- **NLI task:** given a **premise** (retrieved chunk) and a **hypothesis** (answer sentence), classify as **entailment / neutral / contradiction**.
- **MNLI / SNLI:** the standard training datasets; you'll use pretrained models fine-tuned on them, and know that domain transfer is imperfect.
- **Softmax probabilities and label ordering:** models output logits over 3 classes; the index→label mapping (`model.config.id2label`) differs between models — a classic bug source (called out in Week 2).
- **Cross-encoder vs. bi-encoder:** NLI models here are cross-encoders (premise+hypothesis scored jointly) — accurate but can't pre-index; embeddings are bi-encoders (encode separately, compare vectors).
- **The 512-token limit:** NLI inputs get truncated, so you need **chunking / sliding windows** over long premises.
- **Known NLI weaknesses:** exact numbers, dates, and subtle negation — motivates the planned rule-based checker.

## 3. Embeddings & vector retrieval

- **Sentence embeddings** and `all-MiniLM-L6-v2`; how sentences map to dense vectors.
- **Cosine similarity / inner product / L2 distance** — which metric a FAISS index uses and how to normalize vectors correctly.
- **Chunking with overlap:** chunk-size vs. context-completeness tradeoff (~200–300 tokens, overlap to avoid cut facts).
- **FAISS basics:** build/persist an index, `top-k` search, approximate nearest neighbor vs. exact. (Chroma is the optional alternative.)
- **Retrieval quality (recall@k):** if the right chunk isn't retrieved, detection can't succeed, so sanity-check retrieval separately.

## 4. LLM generation & cost control

- **Prompting for RAG:** instruct "answer only from context" vs. deliberately relaxing it to induce hallucinations for the test set.
- **Sampling basics:** temperature/decoding and why determinism helps evaluation.
- **Response caching:** hash(prompt) → saved JSON so you never pay twice; essential for the free demo.
- **API/key hygiene:** `.env`, `python-dotenv`, `.gitignore`, never commit keys; Anthropic SDK usage.

## 5. Detector design

- **Verdict pipeline:** sentence → NLI score(s) → label + best supporting chunk/evidence.
- **Aggregation strategies:** per-chunk max entailment vs. concatenated top-k vs. sliding windows over context.
- **Thresholding and the operating point:** why you tune on a **dev split** and report on a held-out **test split**.
- **Contradiction handling:** `1 − entailment` vs. contradiction vs. neutral scores — which catches which hallucination type.
- **Sentence segmentation** (spaCy/pysbd) and, as a stretch goal, **atomic claim decomposition** and **evidence-span extraction**.
- **Interfaces-first thinking:** the plan defines stable `NLIScorer.score()` and `Detector.check()` contracts so models and components stay swappable.

## 6. Evaluation & ML metrics (the most important week)

- **Annotation:** building a `(question, context, sentence, label)` JSONL set, label balance, and **inter-annotator agreement (Cohen's kappa)**.
- **Metrics:** precision, recall, F1, accuracy, **confusion matrix**; **AUROC** and **PR curves** (and why PR is better under class imbalance).
- **Threshold tuning** and **dev/test separation** to avoid leakage.
- **Baselines:** the **cosine-similarity detector** is what you must beat — internalize what a fair comparison looks like.
- **Public benchmarks:** RAGTruth and HaluEval subsets for external validity.
- **Error analysis** by hallucination type; **confidence intervals** for a small hand-labeled set.
- **Accuracy vs. latency vs. model size** tradeoffs (CPU inference).

## 7. Engineering & tooling

- **Python packaging/env:** virtualenv, `requirements.txt`, module layout (`python -m src...`).
- **Libraries:** `transformers`, `torch`, `sentence-transformers`, `faiss-cpu`, `scikit-learn`, `pandas`, `matplotlib`, `streamlit`, `pytest`.
- **Hugging Face model loading** and **batched inference** for throughput.
- **Testing:** unit tests for chunker, segmenter, detector.
- **Git habits:** meaningful commits, milestone tags, keeping the labeled dataset in-repo.
- **Deployment constraints:** HF Spaces / Streamlit Community Cloud free CPU tier → small model, memory limits, cached examples for zero API cost.

## 8. Supporting background (helpful, not blocking)

- Basic **linear algebra** (vectors, cosine), **probability/softmax**, and **classification-metric intuition**.
- Enough **neural-network literacy** to load and call pretrained models (you don't need to train from scratch).
- Light **linguistics** awareness: negation, coreference, numerals/dates.

---

## Suggested learning order

1. **RAG end-to-end** + why similarity fails (Section 1) — read the docs against this.
2. **NLI fundamentals** (Section 2), then play with 2–3 models on toy examples in a notebook.
3. **Embeddings + FAISS + chunking** (Section 3) — build `retrieve()` first.
4. **Metrics + annotation** (Section 6) — start early; it's the project's credibility.
5. **Detector aggregation + thresholding** (Section 5).
6. **Caching, Streamlit, deployment, testing** (Section 7) last.
