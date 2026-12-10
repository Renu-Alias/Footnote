# RAG Hallucination Detector: Project Plan & Starter Repo

> One-liner: A sentence-level checker that uses entailment models to verify whether each claim in a RAG chatbot's answer is actually supported by the retrieved documents, and shows the evidence (or the lack of it).

---

## 1. Starter Repo Structure

```
project-name/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example                 # ANTHROPIC_API_KEY=... (never commit the real .env)
│
├── data/
│   ├── raw_docs/                # your small corpus (txt/md/pdf)
│   ├── processed/               # chunks, embeddings metadata
│   ├── eval/
│   │   ├── labeled_triples.jsonl    # hand-labeled test set
│   │   ├── cached_answers.jsonl     # pre-generated LLM answers (free demo)
│   │   └── public_benchmarks/       # RAGTruth / HaluEval subsets
│   └── index/                   # FAISS/Chroma persisted index
│
├── src/
│   ├── __init__.py
│   ├── config.py                # model names, thresholds, paths
│   ├── ingest/
│   │   ├── loader.py            # read documents
│   │   └── chunker.py           # split into overlapping chunks
│   ├── retrieval/
│   │   ├── embedder.py          # sentence-transformers wrapper
│   │   └── vector_store.py      # FAISS/Chroma wrapper
│   ├── generation/
│   │   ├── llm_client.py        # Claude API wrapper + caching
│   │   └── prompts.py           # RAG prompt templates
│   ├── detection/
│   │   ├── segmenter.py         # sentence split (spaCy/pysbd), later claim split
│   │   ├── nli.py               # NLI model wrapper (batched)
│   │   ├── cosine_baseline.py   # similarity-only detector for comparison
│   │   └── detector.py          # ties it together: sentence -> verdict + evidence
│   ├── evaluation/
│   │   ├── metrics.py           # precision/recall/F1, PR curves
│   │   ├── run_eval.py          # runs both detectors on the test set
│   │   └── error_analysis.py    # breakdown by hallucination type
│   └── pipeline.py              # question -> retrieve -> generate -> detect
│
├── app/
│   └── streamlit_app.py         # demo UI
│
├── notebooks/
│   ├── 01_explore_nli_models.ipynb
│   ├── 02_threshold_tuning.ipynb
│   └── 03_error_analysis.ipynb
│
├── tests/
│   ├── test_chunker.py
│   ├── test_segmenter.py
│   └── test_detector.py
│
└── reports/
    ├── figures/                 # PR curves, confusion matrices
    └── final_report.md
```

### Suggested `requirements.txt`

```
transformers
torch
sentence-transformers
faiss-cpu
chromadb            # optional alternative to FAISS
anthropic
spacy               # or pysbd for sentence splitting
scikit-learn
pandas
matplotlib
streamlit
python-dotenv
pytest
```

### Core interfaces (keep these stable so modules stay swappable)

```python
# detection/nli.py
class NLIScorer:
    def score(self, premises: list[str], hypotheses: list[str]) -> list[dict]:
        """Returns [{'entailment': p, 'neutral': p, 'contradiction': p}, ...]"""

# detection/detector.py
class Detector:
    def check(self, answer: str, retrieved_chunks: list[str]) -> list[SentenceVerdict]:
        """One verdict per sentence: label, entailment score, best supporting chunk/span."""
```

---

## 2. Week-by-Week Plan

**Timeline:** 5 weeks core + 1 optional buffer/stretch week. Approx. 10-15 hrs/week.

### Week 1: Foundations & Retrieval

**Goal:** A working retrieval pipeline and a solid understanding of NLI.

- [ ] Set up repo, virtual env, Git, `.gitignore`, `.env` handling
- [ ] Pick a small, well-defined corpus (e.g., 20-50 documents on one topic: a product manual, a university handbook, a set of Wikipedia articles). Choose something where you can verify facts by hand.
- [ ] Implement `loader.py` and `chunker.py` (try ~200-300 tokens with overlap; keep chunk size a config parameter)
- [ ] Embed chunks with `all-MiniLM-L6-v2`, index with FAISS
- [ ] Write a function `retrieve(query, k)` and manually sanity-check results on 10-15 queries
- [ ] Read up on NLI: entailment / neutral / contradiction, MNLI dataset. Play with 2-3 models in a notebook on toy examples.

**Deliverable:** `retrieve("some question")` returns sensible chunks. Notebook `01_explore_nli_models.ipynb` with observations.

### Week 2: Generation + Detection MVP

**Goal:** End-to-end pipeline that flags unsupported sentences.

- [ ] Implement `llm_client.py` with response caching (hash of prompt -> saved JSON) so you never pay twice for the same call
- [ ] Write the RAG prompt (instruct the model to answer only from context; you will *also* test without this instruction to induce more hallucinations)
- [ ] Implement `segmenter.py` (sentence splitting; handle abbreviations and lists)
- [ ] Implement `nli.py`: batched inference, softmax over labels, correct label ordering for the model you use (check `model.config.id2label`, it differs between models)
- [ ] Implement `detector.py` v1: for each sentence, run NLI against each retrieved chunk (premise = chunk, hypothesis = sentence), take max entailment score, flag if below threshold
- [ ] Wire everything in `pipeline.py`; run on 10 questions and eyeball the output

**Deliverable:** CLI command that takes a question and prints the answer with each sentence marked supported/unsupported.

### Week 3: Test Set & Baseline

**Goal:** The measurement infrastructure. This is the most important week.

- [ ] Generate answers for 60-100 questions. Include three question types:
  - answerable from the docs
  - partially answerable
  - not answerable from the docs (to induce hallucinations)
- [ ] Split answers into sentences and hand-label each: `supported` / `unsupported`. Optionally add a type tag: `fabricated_entity`, `wrong_number`, `contradiction`, `unsupported_inference`, `other`
- [ ] Target **200-300 labeled sentences**. Store as JSONL:
  ```json
  {"id": 17, "question": "...", "retrieved": ["..."], "sentence": "...", "label": "unsupported", "type": "wrong_number"}
  ```
- [ ] Implement `cosine_baseline.py`: max cosine similarity between the sentence and each chunk, flag if below threshold
- [ ] Implement `metrics.py`: precision, recall, F1, accuracy, PR curve, AUROC
- [ ] Have a friend label ~50 items independently and compute inter-annotator agreement (Cohen's kappa). This adds real credibility.

**Deliverable:** `run_eval.py` outputs a table comparing NLI vs. cosine baseline on your test set.

### Week 4: Improve the Detector

**Goal:** Turn v1 into something noticeably better, with evidence.

- [ ] **Threshold tuning:** plot PR curves for both detectors; choose thresholds on a dev split and report on a held-out test split (avoid tuning on the test set)
- [ ] **Multi-chunk support:** compare (a) per-chunk max, (b) concatenated top-k chunks (mind the ~512 token limit), (c) sliding windows over concatenated context
- [ ] **Model comparison:** e.g., `cross-encoder/nli-deberta-v3-small` vs. `facebook/bart-large-mnli` vs. `roberta-large-mnli`. Record accuracy AND latency per sentence on CPU.
- [ ] **Contradiction handling:** try flagging on `(1 - entailment)` vs. `contradiction` vs. `neutral` separately, and see which catches which hallucination type
- [ ] **Run on a public benchmark subset** (RAGTruth or HaluEval) so your numbers are comparable to something external
- [ ] Start `error_analysis.py`: break down misses by hallucination type

**Deliverable:** Results tables and figures in `reports/figures/`; notebook `02_threshold_tuning.ipynb`.

### Week 5: Demo UI, Deployment, Write-up

**Goal:** Something people can click, and a report that tells the story.

- [ ] Streamlit app with:
  - question input (and/or pasted answer + context mode that needs no LLM)
  - answer displayed with sentences color-coded (green supported / amber uncertain / red unsupported)
  - click a sentence to see the best supporting chunk with the evidence span highlighted
  - sidebar sliders for threshold and model choice
  - a "Compare with cosine baseline" toggle (your USP)
- [ ] Add cached example questions so the deployed demo works with **zero API cost**
- [ ] Deploy to Hugging Face Spaces (or Streamlit Community Cloud). Use a small NLI model and check memory limits.
- [ ] Write `README.md` (problem, approach, results table, GIF of the demo, limitations, how to run)
- [ ] Write `final_report.md`: method, dataset construction, results, error analysis, limitations, future work
- [ ] Add basic unit tests for chunker, segmenter, detector

**Deliverable:** Public demo link, polished README, report.

### Week 6 (Optional): Stretch Goals

Pick one or two:

- **Atomic claim decomposition:** split compound sentences into single claims (rule-based or via an LLM call) before NLI; measure the change in recall
- **Evidence span extraction:** highlight the specific sentence in the chunk that supports the claim
- **Fine-tune a small NLI model** on your labeled data (or on a domain-specific set) and show the domain-transfer improvement
- **LLM-as-judge comparison:** compare NLI detection against asking Claude "is this supported?" (accuracy, cost, latency)
- **Numeric/entity checker:** a lightweight rule layer that catches wrong numbers and dates, which NLI models are known to be weak at

---

## 3. Evaluation Checklist (what your report should contain)

| Item | Why it matters |
|---|---|
| Labeled test set size and label distribution | Shows the numbers are meaningful |
| Inter-annotator agreement (kappa) | Shows labels are trustworthy |
| NLI vs. cosine baseline (P/R/F1/AUROC) | Your core claim |
| PR curves and chosen threshold | Shows a principled operating point |
| Per-hallucination-type recall | Shows *where* it works and fails |
| Model comparison with latency | Shows the accuracy/speed tradeoff |
| Public benchmark result | External validity |
| Limitations section | Shows maturity |

---

## 4. Risks & How to Handle Them

| Risk | Mitigation |
|---|---|
| Too few hallucinations in LLM answers (Claude is good at staying grounded) | Remove the "answer only from context" instruction, ask about things outside the docs, and/or hand-write or perturb some sentences (swap numbers, negate claims) to balance the set. State this in the report. |
| Labeling takes longer than expected | Start labeling in Week 2, a little each day, and set a hard cap on set size |
| NLI model is slow on free CPU tier | Use a smaller model in the deployed demo and keep the large ones for offline evaluation |
| Context longer than the NLI max input (~512 tokens) | Chunk the premise, score each window, take the max |
| Scope creep | Freeze features at the end of Week 4. Stretch goals only after the report draft exists. |
| API costs | Cache every LLM call; pre-generate the eval answers once |

---

## 5. Known Limitations (put these in your README)

1. NLI models trained on MNLI may transfer imperfectly to domain-specific or technical text.
2. Entailment is not the same as truth: a sentence can be entailed yet misleading in context.
3. Sentence-level checking misses errors that only appear across sentences.
4. Input length limits truncate long premises.
5. NLI models are weak at exact numbers, dates, and negation in some cases.
6. Small hand-labeled test sets limit statistical confidence; report confidence intervals if you can.

---

## 6. Git Habits Worth Keeping

- Commit at least once per working session with clear messages (`add batched NLI scorer`, not `update`)
- Tag milestones: `v0.1-mvp`, `v0.2-eval`, `v1.0-demo`
- Keep the labeled dataset in the repo (it is part of your contribution)
- Never commit API keys; use `.env` and `.gitignore`
