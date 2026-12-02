"""
Command line runner for the Music Recommender System.

Demonstrates recommendation scoring, reliability filtering,
input and output validation, and adversarial profile testing.
"""

from .recommender import load_songs, recommend_songs
from .reliability import evaluate_recommendations, classify_reliability
from .validation import (
    validate_preferences,
    validate_k,
    validate_recommendations
)


def main() -> None:
    songs = load_songs("data/songs.csv")

    profiles = {
        "High-Energy Pop": {
            "favorite_genre": "pop",
            "favorite_mood": "happy",
            "target_energy": 0.9
        },
        "Chill Lofi": {
            "favorite_genre": "lofi",
            "favorite_mood": "chill",
            "target_energy": 0.2
        },
        "Intense Rock": {
            "favorite_genre": "rock",
            "favorite_mood": "intense",
            "target_energy": 0.95
        },
        "Unsupported Preferences": {
            "favorite_genre": "experimental",
            "favorite_mood": "mysterious",
            "target_energy": 0.5
        },
        "Invalid Energy": {
            "favorite_genre": "pop",
            "favorite_mood": "happy",
            "target_energy": 1.5
        }
    }

    for profile_name, profile in profiles.items():
        user_prefs = {
            "genre": profile["favorite_genre"],
            "mood": profile["favorite_mood"],
            "energy": profile["target_energy"]
        }

        k = 5

        try:
            # Validate inputs before generating recommendations.
            validate_preferences(user_prefs)
            validate_k(k)

            # Score and rank the entire song catalog.
            recommendations = recommend_songs(
                user_prefs, songs, k=len(songs)
            )

            # Validate ranked outputs before filtering.
            validate_recommendations(recommendations)

            # Apply reliability filtering.
            report = evaluate_recommendations(
                recommendations, k=k, min_score=0.60
            )

            # Validate final recommendations.
            validate_recommendations(report.recommendations)

        except ValueError as error:
            print(f"\n{profile_name} — Validation Error")
            print(f"Warning: {error}")
            continue

        print(f"\n{profile_name} — Reliable Recommendations")
        print("=" * (len(profile_name) + 30))

        for rank, rec in enumerate(
            report.recommendations, start=1
        ):
            song, score, explanation = rec

            print(f"\n{rank}. {song['title']}")
            print(f"   Artist: {song['artist']}")
            print(f"   Score: {score:.2f}")
            print(f"   Reliability: {classify_reliability(score)}")
            print("   Reasons:")

            for reason in explanation.split("; "):
                print(f"   - {reason}")

        print("\nReliability Summary")
        print("-------------------")
        print(f"Recommendations returned: {len(report.recommendations)}")
        print(f"Weak matches rejected: {report.rejected_count}")
        print(f"Average match score: {report.average_score:.2f}")

        for warning in report.warnings:
            print(f"Warning: {warning}")


if __name__ == "__main__":
    main()
