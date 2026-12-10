"""Sentence-level detector.

Interface stub only — no implementation yet. See project_plan.md.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SentenceVerdict:
    """Verdict for a single sentence of an answer."""

    sentence: str
    label: str  # "supported" | "uncertain" | "unsupported"
    entailment_score: float
    best_chunk: str | None = None
    evidence_span: str | None = None


class Detector:
    """Turns an answer plus retrieved chunks into one verdict per sentence."""

    def check(self, answer: str, retrieved_chunks: list[str]) -> list[SentenceVerdict]:
        """Return one verdict per sentence: label, entailment score, best chunk/span."""
        raise NotImplementedError
