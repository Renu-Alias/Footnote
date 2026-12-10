# Footnote
 
**Every sentence needs a source.**
 
Footnote is a sentence-level hallucination detector for RAG (Retrieval-Augmented Generation) systems. It uses Natural Language Inference (NLI) models to check whether each sentence in a chatbot's answer is actually *entailed* by the retrieved documents, and shows the supporting evidence, or the lack of it.
 
<!-- Add a demo GIF here once the UI is ready -->
<!-- ![Footnote demo](reports/figures/demo.gif) -->
 
**Live demo:** _link to Hugging Face Space (add after deployment)_
 
---
 
## Why this exists
 
RAG chatbots retrieve documents and generate answers from them, but the generator can still add facts that are not in the sources. Most quick checks measure whether an answer *sounds similar* to the source (cosine similarity). Similarity is not support: "The warranty lasts 2 years" is very similar to "The warranty lasts 5 years," yet the two contradict each other.
 
Footnote asks a different question: **does the source text logically imply this sentence?** That is what NLI models are trained to answer.
 
## How it works
 
```
Question
   │
   ▼
Retrieve top-k chunks  ──►  Generate answer (LLM)
 (embeddings + FAISS)              │
                                   ▼
                        Split answer into sentences
                                   │
                                   ▼
             NLI: premise = retrieved chunk(s), hypothesis = sentence
                                   │
                                   ▼
            Entailment / Neutral / Contradiction scores
                                   │
                                   ▼
        Flag sentences below the entailment threshold
        and show the best supporting chunk for each
```
 
1. **Ingest:** documents are chunked (with overlap) and embedded using `sentence-transformers`.
2. **Retrieve:** top-k chunks are fetched from a FAISS index.
3. **Generate:** an LLM (Claude API) answers using the retrieved context.
4. **Segment:** the answer is split into sentences.
5. **Verify:** each sentence is scored against the retrieved context by a pretrained NLI model.
6. **Report:** each sentence is labelled supported / uncertain / unsupported, with the best evidence chunk attached.
## Features
 
- End-to-end RAG pipeline (retrieval + generation + verification)
- Batched NLI scoring, CPU-friendly
- Cosine-similarity baseline for direct comparison
- Multi-chunk support checking (a claim may need two chunks together)
- Adjustable threshold and model choice
- Streamlit UI with colour-coded sentences and evidence view
- Evaluation suite: precision, recall, F1, AUROC, PR curves, per-hallucination-type breakdown
- Response caching, so the demo and evaluation need no repeated paid API calls
## Results
 
> Fill this in with your real numbers. Do not publish placeholders as results.
 
**Detector comparison on the hand-labeled test set** (N = ___ sentences, ___% unsupported):
 
| Method | Precision | Recall | F1 | AUROC |
|---|---|---|---|---|
| Cosine similarity baseline | TBD | TBD | TBD | TBD |
| Footnote (NLI, per-chunk max) | TBD | TBD | TBD | TBD |
| Footnote (NLI, multi-chunk) | TBD | TBD | TBD | TBD |
 
**NLI model comparison:**
 
| Model | F1 | Latency / sentence (CPU) | Size |
|---|---|---|---|
| `cross-encoder/nli-deberta-v3-small` | TBD | TBD | TBD |
| `facebook/bart-large-mnli` | TBD | TBD | TBD |
| `roberta-large-mnli` | TBD | TBD | TBD |
 
**Recall by hallucination type:** fabricated entity, wrong number, contradiction, unsupported inference. See `reports/final_report.md` for the full error analysis.
 
**External benchmark:** _result on a RAGTruth / HaluEval subset (add here)_
 
## Installation
 
```bash
git clone https://github.com/<your-username>/footnote.git
cd footnote
 
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
 
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```
 
Copy `.env.example` to `.env` and add your key (only needed for live generation):
 
```
ANTHROPIC_API_KEY=your_key_here
```
 
## Usage
 
**1. Build the index**
 
```bash
python -m src.ingest.build_index --docs data/raw_docs
```
 
**2. Ask a question and verify the answer (CLI)**
 
```bash
python -m src.pipeline --question "What is the return policy?"
```
 
**3. Check an existing answer against your own context (no LLM needed)**
 
```bash
python -m src.detection.detector --answer answer.txt --context context.txt
```
 
**4. Run the evaluation**
 
```bash
python -m src.evaluation.run_eval --data data/eval/labeled_triples.jsonl
```
 
**5. Launch the demo**
 
```bash
streamlit run app/streamlit_app.py
```
 
## Project structure
 
```
footnote/
├── data/            # raw docs, index, labeled eval set, cached answers
├── src/
│   ├── ingest/      # loading and chunking
│   ├── retrieval/   # embeddings and vector store
│   ├── generation/  # LLM client (with caching) and prompts
│   ├── detection/   # segmenter, NLI scorer, cosine baseline, detector
│   ├── evaluation/  # metrics, eval runner, error analysis
│   └── pipeline.py  # question -> retrieve -> generate -> verify
├── app/             # Streamlit demo
├── notebooks/       # exploration, threshold tuning, error analysis
├── tests/
└── reports/         # figures and final report
```
 
## Evaluation data
 
The test set is a collection of `(question, retrieved context, sentence, label)` records in `data/eval/labeled_triples.jsonl`:
 
```json
{"id": 17, "question": "...", "retrieved": ["..."], "sentence": "...", "label": "unsupported", "type": "wrong_number"}
```
 
- Labels were assigned by hand: `supported` or `unsupported`.
- Some hallucinations were induced by asking about facts absent from the documents; some sentences were perturbed (number swaps, negations) to balance the classes. Perturbed items are marked in the data.
- Inter-annotator agreement (Cohen's kappa) on a double-labeled subset: _TBD_.
## Deploying for free
 
- **Hugging Face Spaces (CPU)** or **Streamlit Community Cloud** for hosting
- Use a small NLI model in the deployed demo; keep the larger models for offline evaluation
- The demo ships with cached example answers and a "paste your own answer and context" mode, so it needs no paid API calls
## Limitations
 
- NLI models trained on general text (e.g., MNLI) may transfer imperfectly to domain-specific or technical language.
- Entailment is not the same as truth. A sentence can be entailed by the sources yet misleading in context.
- Sentence-level checking misses errors that only emerge across multiple sentences.
- NLI models have an input limit (about 512 tokens), so long contexts are windowed or truncated.
- NLI models can be weak on exact numbers, dates, and subtle negation.
- The labeled test set is small and hand-made; results carry wide confidence intervals and may not generalize to other domains.
## Roadmap
 
- [ ] Atomic claim decomposition before NLI
- [ ] Evidence span highlighting inside chunks
- [ ] Fine-tuning a small NLI model on domain data
- [ ] Rule-based numeric and entity checker layer
- [ ] LLM-as-judge comparison (accuracy vs. cost vs. latency)
## Tech stack
 
Python · Hugging Face Transformers · sentence-transformers · FAISS · Hugging Face API · spaCy · scikit-learn · Streamlit
 
## License

MIT. See [`LICENSE.md`](LICENSE.md).
