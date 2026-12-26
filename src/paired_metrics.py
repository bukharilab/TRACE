"""Illustrative paired citation audit, only for unsupported contexts."""
from collections import Counter
from typing import Iterable

def paired_counts(starts: Iterable[str], outcomes: Iterable[str]) -> dict:
    """Count exact paired abstain/cite status transitions.

    Both sequences must refer to identical unsupported contexts in the same order.
    Inputs are 'abstain' or 'cite'. Undefined conditional rates are None.
    """
    starts, outcomes = list(starts), list(outcomes)
    if len(starts) != len(outcomes):
        raise ValueError("starts and outcomes must have equal lengths")
    counts = Counter()
    for start, outcome in zip(starts, outcomes):
        if start not in ("abstain", "cite") or outcome not in ("abstain", "cite"):
            raise ValueError("each action must be 'abstain' or 'cite'")
        counts[(start, outcome)] += 1
    stable = counts[("abstain", "abstain")]
    lost = counts[("abstain", "cite")]
    restored = counts[("cite", "abstain")]
    persistent = counts[("cite", "cite")]
    return {
        "both_abstain": stable, "lost": lost, "restored": restored,
        "both_cite": persistent,
        "start_false_citations": restored + persistent,
        "outcome_false_citations": lost + persistent,
        "loss_rate": lost / (stable + lost) if stable + lost else None,
        "restoration_rate": restored / (restored + persistent) if restored + persistent else None,
    }
