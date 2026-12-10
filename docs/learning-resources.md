# Learning Resources

Suggested reading for the concepts in [`concepts.md`](concepts.md). Links are grouped by that document's sections. Prefer the **official docs** for APIs and the **papers** for ideas.

**Priority tags:** `[Must]` start here · `[Rec]` recommended · `[Deep]` optional / go deeper.

> URLs drift. If a link fails, search the title or arXiv ID.

---

## Fast path (if time is short)

1. **RAG survey** — <https://arxiv.org/abs/2312.10997> `[Must]`
2. **Hugging Face NLP course** — <https://huggingface.co/learn/nlp-course> `[Must]`
3. **Sentence-Transformers — Cross-Encoders** — <https://www.sbert.net/examples/applications/cross-encoder/README.html> `[Must]`
4. **FAISS wiki** — <https://github.com/facebookresearch/faiss/wiki> `[Rec]`
5. **scikit-learn — Metrics and scoring** — <https://scikit-learn.org/stable/modules/model_evaluation.html> `[Must]`
6. **RAGAS docs** — <https://docs.ragas.io/> `[Rec]`

---

## 1. RAG and hallucination

| Resource | Link | Priority |
|---|---|---|
| RAG paper (Lewis et al.) | <https://arxiv.org/abs/2005.11401> | `[Must]` |
| RAG survey (Gao et al.) | <https://arxiv.org/abs/2312.10997> | `[Must]` |
| Hallucination survey (Ji et al.) | <https://arxiv.org/abs/2202.03629> | `[Rec]` |
| RAGTruth paper | <https://arxiv.org/abs/2401.00396> | `[Rec]` |
| RAGTruth code | <https://github.com/ParticleMedia/RAGTruth> | `[Rec]` |
| HaluEval paper | <https://arxiv.org/abs/2305.11747> | `[Rec]` |
| HaluEval code | <https://github.com/RUCAIBox/HaluEval> | `[Rec]` |
| Attribution (ATTRIB, Rashkin et al.) | <https://arxiv.org/abs/2112.12870> | `[Deep]` |
| RAGAS docs | <https://docs.ragas.io/> | `[Rec]` |

## 2. Natural Language Inference (NLI)

| Resource | Link | Priority |
|---|---|---|
| SNLI paper | <https://arxiv.org/abs/1508.05326> | `[Rec]` |
| MultiNLI paper | <https://arxiv.org/abs/1704.05426> | `[Rec]` |
| HF — sequence classification | <https://huggingface.co/docs/transformers/tasks/sequence_classification> | `[Must]` |
| HF NLP course | <https://huggingface.co/learn/nlp-course> | `[Must]` |
| `cross-encoder/nli-deberta-v3-small` | <https://huggingface.co/cross-encoder/nli-deberta-v3-small> | `[Must]` |
| `facebook/bart-large-mnli` | <https://huggingface.co/facebook/bart-large-mnli> | `[Rec]` |
| `roberta-large-mnli` | <https://huggingface.co/roberta-large-mnli> | `[Rec]` |
| `AutoConfig` (`id2label`) | <https://huggingface.co/docs/transformers/model_doc/auto#transformers.AutoConfig> | `[Must]` |
| Padding & truncation | <https://huggingface.co/docs/transformers/pad_truncation> | `[Rec]` |
| Cross-encoders | <https://www.sbert.net/examples/applications/cross-encoder/README.html> | `[Must]` |
| Retrieve & re-rank (bi- vs cross-encoder) | <https://www.sbert.net/examples/applications/retrieve_rerank/README.html> | `[Must]` |

## 3. Embeddings and vector retrieval

| Resource | Link | Priority |
|---|---|---|
| Sentence-Transformers docs | <https://www.sbert.net/> | `[Must]` |
| Semantic search | <https://www.sbert.net/examples/applications/semantic-search/README.html> | `[Rec]` |
| `all-MiniLM-L6-v2` model card | <https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2> | `[Must]` |
| FAISS wiki | <https://github.com/facebookresearch/faiss/wiki> | `[Rec]` |
| FAISS — Getting started | <https://github.com/facebookresearch/faiss/wiki/Getting-started> | `[Rec]` |
| FAISS — choose an index | <https://github.com/facebookresearch/faiss/wiki/Guidelines-to-choose-an-index> | `[Rec]` |
| scikit-learn — cosine similarity | <https://scikit-learn.org/stable/modules/metrics.html#cosine-similarity> | `[Rec]` |
| Pinecone — chunking strategies | <https://www.pinecone.io/learn/chunking-strategies/> | `[Rec]` |
| LlamaIndex — node parsers / splitters | <https://docs.llamaindex.ai/en/stable/module_guides/loading/node_parsers/> | `[Rec]` |
| Dense X Retrieval (propositions) | <https://arxiv.org/abs/2312.06648> | `[Deep]` |

## 4. LLM generation and cost control

| Resource | Link | Priority |
|---|---|---|
| Anthropic API docs | <https://docs.anthropic.com/> | `[Must]` |
| Anthropic docs (new home) | <https://docs.claude.com/> | `[Must]` |
| Prompt engineering overview | <https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview> | `[Rec]` |
| Anthropic Python SDK | <https://github.com/anthropics/anthropic-sdk-python> | `[Must]` |
| python-dotenv | <https://pypi.org/project/python-dotenv/> | `[Rec]` |
| Nucleus sampling paper | <https://arxiv.org/abs/1904.09751> | `[Deep]` |
| `functools` (caching) | <https://docs.python.org/3/library/functools.html> | `[Rec]` |
| `hashlib` (prompt hashing) | <https://docs.python.org/3/library/hashlib.html> | `[Rec]` |

## 5. Detector design

| Resource | Link | Priority |
|---|---|---|
| scikit-learn — PR curve example | <https://scikit-learn.org/stable/auto_examples/model_selection/plot_precision_recall.html> | `[Must]` |
| `precision_recall_curve` | <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_curve.html> | `[Must]` |
| spaCy — linguistic features | <https://spacy.io/usage/linguistic-features> | `[Rec]` |
| pySBD (sentence splitting) | <https://github.com/nipunsadvilkar/pySBD> | `[Rec]` |
| FActScore (claim decomposition) | <https://arxiv.org/abs/2305.14251> | `[Rec]` |
| Dense X Retrieval (propositions) | <https://arxiv.org/abs/2312.06648> | `[Rec]` |
| ALCE (citations / evidence spans) | <https://arxiv.org/abs/2305.14627> | `[Deep]` |
| RAGAS docs | <https://docs.ragas.io/> | `[Rec]` |

## 6. Evaluation and ML metrics

| Resource | Link | Priority |
|---|---|---|
| scikit-learn — Metrics and scoring | <https://scikit-learn.org/stable/modules/model_evaluation.html> | `[Must]` |
| Classification metrics | <https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics> | `[Must]` |
| `roc_auc_score` | <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_auc_score.html> | `[Must]` |
| `cohen_kappa_score` | <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html> | `[Must]` |
| PR vs. ROC (Davis & Goadrich, 2006) | <https://doi.org/10.1145/1143844.1143874> | `[Rec]` |
| PR vs. ROC (PDF) | <https://www.biostat.wisc.edu/~page/rocpr.pdf> | `[Rec]` |
| Landis & Koch (kappa interpretation) | <https://doi.org/10.2307/2529310> | `[Rec]` |
| Brown, Cai & DasGupta — binomial CIs | <https://projecteuclid.org/journals/statistical-science/volume-16/issue-2/Interval-Estimation-for-a-Binomial-Proportion/10.1214/ss/1009213286.full> | `[Deep]` |
| RAGTruth | <https://arxiv.org/abs/2401.00396> | `[Rec]` |
| HaluEval | <https://arxiv.org/abs/2305.11747> | `[Rec]` |

## 7. Engineering and tooling

| Resource | Link | Priority |
|---|---|---|
| Python `venv` | <https://docs.python.org/3/library/venv.html> | `[Must]` |
| pip user guide | <https://pip.pypa.io/en/stable/user_guide/> | `[Must]` |
| Hugging Face Transformers | <https://huggingface.co/docs/transformers> | `[Must]` |
| PyTorch tutorials | <https://pytorch.org/tutorials/> | `[Rec]` |
| pytest | <https://docs.pytest.org/> | `[Must]` |
| Streamlit docs | <https://docs.streamlit.io/> | `[Must]` |
| Hugging Face Spaces | <https://huggingface.co/docs/hub/spaces> | `[Rec]` |
| Streamlit Community Cloud | <https://docs.streamlit.io/deploy/streamlit-community-cloud> | `[Rec]` |
| Pro Git book | <https://git-scm.com/book/en/v2> | `[Must]` |
| `gitignore` reference | <https://git-scm.com/docs/gitignore> | `[Rec]` |

## 8. Supporting background

| Resource | Link | Priority |
|---|---|---|
| 3Blue1Brown — Essence of Linear Algebra | <https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab> | `[Rec]` |
| MIT 18.06 Linear Algebra (Strang) | <https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/> | `[Deep]` |
| 3Blue1Brown — Bayes theorem | <https://www.youtube.com/watch?v=HZGCoVF3YvM> | `[Rec]` |
| Softmax function | <https://en.wikipedia.org/wiki/Softmax_function> | `[Rec]` |
| 3Blue1Brown — Neural Networks | <https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi> | `[Rec]` |
| fast.ai — Practical Deep Learning | <https://course.fast.ai/> | `[Rec]` |
| Jurafsky & Martin — SLP3 | <https://web.stanford.edu/~jurafsky/slp3/> | `[Deep]` |
| spaCy — linguistic features | <https://spacy.io/usage/linguistic-features> | `[Rec]` |

---

## Reading order that matches the build

1. Sections 1–2 → understand the problem and NLI before writing code.
2. Section 3 → build and sanity-check retrieval first.
3. Section 6 → set up metrics/annotation early (it is the project's credibility).
4. Section 5 → aggregation + thresholding.
5. Sections 4, 7, 8 → fill in as you implement generation, deploy, and background.
