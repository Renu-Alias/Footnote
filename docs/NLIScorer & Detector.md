## `NLIScorer` vs `Detector` (Project : Footnote)

Both are components of the `detection` module, but they serve different purposes in the detection pipeline.

### 1. `NLIScorer` (Natural Language Inference Scorer)

`NLIScorer` evaluates the semantic relationship between two text passages using Natural Language Inference (NLI).

It determines whether a hypothesis is:

- **Entailment:** The hypothesis is supported by the premise.
- **Contradiction:** The hypothesis contradicts the premise.
- **Neutral:** The premise provides insufficient information to determine whether the hypothesis is true or false.

**Example:**

- Premise: "The original document states that the product was launched in 2024."
- Hypothesis: "The product was launched in 2024."
- Result: Entailment.

**Purpose:** Helps identify whether generated content is actually supported by the original source rather than merely being semantically similar.

### 2. `Detector`

`Detector` is the main detection component that identifies potentially unsupported or hallucinated content in generated responses.

It can combine different verification techniques, such as:

- Semantic similarity checking.
- NLI-based entailment and contradiction detection.
- Evidence matching against retrieved documents.
- Confidence scoring.

**Purpose:** Evaluates generated answers against available evidence and identifies claims that may be hallucinated or unsupported.

### How They Work Together

```text
Generated Response
        |
        v
     Detector
        |
        v
   NLIScorer
        |
        v
Compare Claims Against Evidence
        |
        v
Entailment / Contradiction / Neutral
        |
        v
Detection Result
```
1. Call order (control flow): Detector is the entry point, so it is invoked first, and it calls NLIScorer internally.
2. Data/computation order: the NLI comparison must finish before the final verdict can exist.

**In simple terms:**

- `NLIScorer` → Checks whether one statement logically follows from another.
- `Detector` → Uses verification techniques, potentially including `NLIScorer`, to identify unsupported claims or hallucinations.
