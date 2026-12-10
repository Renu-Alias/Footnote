# Learning Resources

Suggested reading for the concepts in [`concepts.md`](concepts.md). Links are grouped by that document's sections. Prefer the **official docs** for APIs and the **papers** for ideas; papers are cited with arXiv IDs so they stay findable even if links move.

**Priority tags:** `[Must]` start here · `[Rec]` recommended · `[Deep]` optional / go deeper.

> URLs drift. If a link fails, search the title or arXiv ID.

---

## Fast path (if time is short)

1. RAG survey — Gao et al., *Retrieval-Augmented Generation for Large Language Models: A Survey* (arXiv:2312.10997) `[Must]`
2. Hugging Face NLP course — Ch. 1, 3, 6 (pipelines, fine-tuning, tokenizers) `[Must]`
3. Sentence-Transformers docs — *Cross-Encoders* + *Bi-Encoders* `[Must]`
4. FAISS wiki — *Getting started* `[Rec]`
5. scikit-learn — *Metrics and scoring* `[Must]`
6. RAGAS docs — faithfulness / context-relevance metrics `[Rec]`

---

## 1. RAG and hallucination

- **RAG paper** — Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks* (arXiv:2005.11401) `[Must]`
- **RAG survey** — Gao et al. (arXiv:2312.10997) `[Must]`
- **Hallucination survey** — Ji et al., *Survey of Hallucination in Natural Language Generation* (arXiv:2202.03629) `[Rec]`
- **RAGTruth** — Niu et al., *A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models* (arXiv:2401.00396) · code: `github.com/ParticleMedia/RAGTruth` `[Rec]`
- **HaluEval** — Li et al., *A Large-Scale Hallucination Evaluation Benchmark for LLMs* (arXiv:2305.11747) · code: `github.com/RUCAIBox/HaluEval` `[Rec]`
- **Attribution / groundedness** — Rashkin et al., *Measuring Attribution in Natural Language Generation Models* (arXiv:2112.12870) `[Deep]`
- **RAGAS** — RAG evaluation metrics docs: `docs.ragas.io` `[Rec]`

## 2. Natural Language Inference (NLI)

- **SNLI** — Bowman et al., *A large annotated corpus for learning natural language inference* (arXiv:1508.05326) `[Rec]`
- **MultiNLI** — Williams et al., *A Broad-Coverage Challenge Corpus for Sentence Understanding through Inference* (arXiv:1704.05426) `[Rec]`
- **Hugging Face — text classification / sequence classification**: `huggingface.co/docs/transformers/tasks/sequence_classification` `[Must]`
- **Hugging Face NLP course** (free): `huggingface.co/learn/nlp-course` — Ch. 3 (fine-tuning) and Ch. 6 (tokenizers) `[Must]`
- **Model cards** (read `id2label`!):
  - `huggingface.co/cross-encoder/nli-deberta-v3-small`
  - `huggingface.co/facebook/bart-large-mnli`
  - `huggingface.co/roberta-large-mnli`
- **`AutoConfig` / `id2label`** — Transformers docs: `huggingface.co/docs/transformers/model_doc/auto#autoconfig` `[Must]`
- **Truncation & max length** — Tokenizer docs: `huggingface.co/docs/transformers/pad_truncation` `[Rec]`
- **Cross-encoders vs. bi-encoders** — `sbert.net/examples/applications/cross-encoder/README.html` and `sbert.net/examples/applications/retrieve_rerank/README.html` `[Must]`

## 3. Embeddings and vector retrieval

- **Sentence-Transformers docs** — `sbert.net` (`[Must]`), especially *Semantic Search* and *Retrieve & Re-Rank*
- **`all-MiniLM-L6-v2` model card** — `huggingface.co/sentence-transformers/all-MiniLM-L6-v2` `[Must]`
- **FAISS wiki** — `github.com/facebookresearch/faiss/wiki` (*Getting started*, *Guidelines to choose an index*) `[Rec]`
- **Cosine similarity (scikit-learn)** — `scikit-learn.org/stable/modules/metrics.html#cosine-similarity` `[Rec]`
- **Chunking strategies** — Pinecone *Chunking Strategies for LLM Applications* (blog) and LlamaIndex *Text splitters* docs `[Rec]`
- **Dense X Retrieval / propositions** — Chen et al. (arXiv:2312.06648), on what granularity to index `[Deep]`

## 4. LLM generation and cost control

- **Anthropic API docs** — `docs.anthropic.com` (or `docs.claude.com`): Messages API, parameters (`temperature`, `max_tokens`) `[Must]`
- **Anthropic prompt engineering overview** — *Prompt engineering* section of the docs `[Rec]`
- **Anthropic Python SDK** — `github.com/anthropics/anthropic-sdk-python` `[Must]`
- **python-dotenv** — `pypi.org/project/python-dotenv/` `[Rec]`
- **Sampling / temperature** — API reference for `temperature`; optional theory: Holtzman et al., *The Curious Case of Neural Text Degeneration* (arXiv:1904.09751) `[Deep]`
- **Caching** — Python `functools.lru_cache` (`docs.python.org/3/library/functools.html`) and `hashlib` (`docs.python.org/3/library/hashlib.html`) `[Rec]`

## 5. Detector design

- **Thresholds / operating point** — scikit-learn *Precision-Recall* example and `precision_recall_curve` docs `[Must]`
- **Sentence segmentation** — spaCy *Linguistic Features* (`spacy.io/usage/linguistic-features`) and pySBD (`github.com/nipunsadvilkar/pySBD`) `[Rec]`
- **Claim decomposition** — FActScore, Min et al. (arXiv:2305.14251); Dense X Retrieval (arXiv:2312.06648) `[Rec]`
- **Evidence / citation spans** — Gao et al., *Enabling Large Language Models to Generate Text with Citations* (ALCE, arXiv:2305.14627) `[Deep]`
- **RAGAS** — faithfulness, answer/context relevance, context precision/recall `[Rec]`

## 6. Evaluation and ML metrics

- **scikit-learn — Metrics and scoring** — `scikit-learn.org/stable/modules/model_evaluation.html` `[Must]`
- **Classification metrics** (precision/recall/F1/confusion matrix) — same page, *Classification metrics* `[Must]`
- **PR vs. ROC** — Davis & Goadrich, *The Relationship Between Precision-Recall and ROC Curves* (ICML 2006) `[Rec]`
- **AUROC** — `roc_auc_score` docs `[Must]`
- **Cohen's kappa / inter-annotator agreement** — `cohen_kappa_score` docs; Landis & Koch (1977) for interpretation bands `[Must]`
- **Confidence intervals for proportions** — Brown, Cai & DasGupta, *Interval Estimation for a Binomial Proportion* (2001); or bootstrap (Efron) `[Rec]`
- **RAGTruth / HaluEval** — see Section 1 `[Rec]`
- **RAGAS** — `docs.ragas.io` `[Rec]`

## 7. Engineering and tooling

- **Python `venv`** — `docs.python.org/3/library/venv.html` `[Must]`
- **pip / requirements files** — `pip.pypa.io/en/stable/user_guide/` `[Must]`
- **Hugging Face Transformers** — `huggingface.co/docs/transformers` (`[Must]`); **PyTorch tutorials** — `pytorch.org/tutorials/` `[Rec]`
- **Batched inference** — Transformers *pipeline* / `Trainer` docs, or write a manual batch loop `[Rec]`
- **pytest** — `docs.pytest.org` (fixtures especially) `[Must]`
- **Streamlit** — `docs.streamlit.io` `[Must]`
- **Hugging Face Spaces** — `huggingface.co/docs/hub/spaces` `[Rec]`
- **Streamlit Community Cloud** — `docs.streamlit.io/deploy/streamlit-community-cloud` `[Rec]`
- **Git** — *Pro Git* book: `git-scm.com/book/en/v2` `[Must]`; `.gitignore` patterns: `git-scm.com/docs/gitignore`

## 8. Supporting background

- **Linear algebra** — 3Blue1Brown, *Essence of Linear Algebra* (YouTube) `[Rec]`; MIT 18.06 (Strang) `[Deep]`
- **Probability / softmax** — 3Blue1Brown *Bayes theorem*; `en.wikipedia.org/wiki/Softmax_function` `[Rec]`
- **Neural network basics** — 3Blue1Brown *Neural Networks* series, or fast.ai *Practical Deep Learning* `[Rec]`
- **Classical NLP** — Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft): `web.stanford.edu/~jurafsky/slp3/` `[Deep]`
- **Linguistics bits** (negation, coreference, numerals) — spaCy linguistic features + SLP3 chapters `[Rec]`

---

## Reading order that matches the build

1. Sections 1–2 → understand the problem and NLI before writing code.
2. Section 3 → build and sanity-check retrieval first.
3. Section 6 → set up metrics/annotation early (it is the project's credibility).
4. Section 5 → aggregation + thresholding.
5. Sections 4, 7, 8 → fill in as you implement generation, deploy, and background.
