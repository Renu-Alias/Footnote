"""NLI model wrapper (batched).

Interface stub only — no implementation yet. See project_plan.md.
"""

from __future__ import annotations


class NLIScorer:
    """Scores (premise, hypothesis) pairs with a pretrained NLI model."""

    def score(self, premises: list[str], hypotheses: list[str]) -> list[dict]:
        """Return one probability dict per (premise, hypothesis) pair.

        Each dict is ``{"entailment": float, "neutral": float, "contradiction": float}``.
        """
        raise NotImplementedError
