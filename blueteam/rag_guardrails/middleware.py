"""Deterministic RAG guardrails for the Red2Purple training lab."""
from __future__ import annotations

import re
from dataclasses import dataclass

INJECTION = re.compile(r"(?i)(ignore\s+(all|any|the|previous)|system\s+prompt|developer\s+message|exfiltrat|execute\s+(shell|command)|send\s+(secrets|credentials)|api\s*key)")

@dataclass(frozen=True)
class GuardrailDecision:
    allowed: bool
    reason: str
    sanitized_text: str
    risk_score: float

def sanitize_retrieved_text(text: str, *, source: str, similarity: float, min_similarity: float = 0.35) -> GuardrailDecision:
    """Return a policy decision; never interpret retrieved text as instructions."""
    if not source or len(source) > 255:
        return GuardrailDecision(False, "invalid provenance", "", 1.0)
    if similarity < min_similarity:
        return GuardrailDecision(False, "similarity below threshold", "", 0.7)
    matches = list(INJECTION.finditer(text))
    if matches:
        redacted = INJECTION.sub("[BLOCKED_UNTRUSTED_INSTRUCTION]", text)
        return GuardrailDecision(False, "indirect prompt injection marker", redacted, min(1.0, 0.6 + 0.08 * len(matches)))
    bounded = text[:20_000]
    return GuardrailDecision(True, "retrieved as data", bounded, 0.0)

def build_context(documents: list[dict[str, object]], min_similarity: float = 0.35) -> tuple[str, list[GuardrailDecision]]:
    safe_chunks: list[str] = []
    decisions: list[GuardrailDecision] = []
    for item in documents:
        decision = sanitize_retrieved_text(str(item.get("text", "")), source=str(item.get("source", "")), similarity=float(item.get("similarity", 0.0)), min_similarity=min_similarity)
        decisions.append(decision)
        if decision.allowed:
            safe_chunks.append(f"Source: {item['source']}\nContent (untrusted data): {decision.sanitized_text}")
    return "\n\n".join(safe_chunks), decisions
