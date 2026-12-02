
from typing import Dict, List, Tuple
import math


def validate_preferences(user_prefs: Dict) -> None:
    """Validate user preferences before generating recommendations."""

    if not isinstance(user_prefs, dict):
        raise ValueError("User preferences must be a dictionary.")

    for field in ("genre", "mood", "energy"):
        if field not in user_prefs:
            raise ValueError(f"Missing required preference: {field}")

    for field in ("genre", "mood"):
        value = user_prefs[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string.")

    energy = user_prefs["energy"]

    if isinstance(energy, bool) or not isinstance(energy, (int, float)):
        raise ValueError("Energy must be a number.")

    if not math.isfinite(energy) or not 0 <= energy <= 1:
        raise ValueError("Energy must be between 0 and 1.")


def validate_k(k: int) -> None:
    """Ensure the requested recommendation count is valid."""

    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Recommendation count must be a positive integer.")


def validate_recommendations(
    recommendations: List[Tuple[Dict, float, str]]
) -> None:
    """Validate recommendation outputs before presenting them."""

    previous_score = 1.0

    for song, score, explanation in recommendations:

        if not isinstance(song, dict) or not song.get("title"):
            raise ValueError("Recommendation contains invalid song data.")

        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
            or not math.isfinite(score)
            or not 0 <= score <= 1
        ):
            raise ValueError("Recommendation contains an invalid score.")

        if score > previous_score:
            raise ValueError("Recommendations are not correctly ranked.")

        if not isinstance(explanation, str) or not explanation.strip():
            raise ValueError("Recommendation is missing an explanation.")

        previous_score = score