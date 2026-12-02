
from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class ReliabilityReport:
    recommendations: List[Tuple[Dict, float, str]]
    rejected_count: int
    average_score: float
    warnings: List[str]


def classify_reliability(score: float) -> str:
    """Classify recommendation strength using score thresholds."""
    if score >= 0.80:
        return "High"
    elif score >= 0.60:
        return "Moderate"
    else:
        return "Low"


def evaluate_recommendations(
    recommendations: List[Tuple[Dict, float, str]],
    k: int = 5,
    min_score: float = 0.60
) -> ReliabilityReport:
    """Evaluate recommendations and filter out weak matches."""

    accepted = []
    warnings = []
    rejected_count = 0

    for song, score, explanation in recommendations:
        if score >= min_score:
            accepted.append((song, score, explanation))
        else:
            rejected_count += 1

    accepted = accepted[:k]

    average_score = (
        sum(rec[1] for rec in accepted) / len(accepted)
        if accepted else 0.0
    )

    if not accepted:
        warnings.append(
            "No reliable recommendations found for this profile."
        )
    elif len(accepted) < k:
        warnings.append(
            f"Only {len(accepted)} of {k} requested "
            "recommendations met the minimum score."
        )

    if any(classify_reliability(rec[1]) == "Moderate"
           for rec in accepted):
        warnings.append(
            "Some recommendations only partially match your preferences."
        )

    return ReliabilityReport(
        recommendations=accepted,
        rejected_count=rejected_count,
        average_score=average_score,
        warnings=warnings
    )