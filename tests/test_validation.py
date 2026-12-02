
import pytest

from src.validation import (
    validate_preferences,
    validate_k,
    validate_recommendations
)


def test_valid_preferences():
    preferences = {
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8
    }

    validate_preferences(preferences)


def test_missing_preference():
    preferences = {
        "genre": "pop",
        "energy": 0.8
    }

    with pytest.raises(ValueError):
        validate_preferences(preferences)


def test_empty_genre():
    preferences = {
        "genre": "",
        "mood": "happy",
        "energy": 0.8
    }

    with pytest.raises(ValueError):
        validate_preferences(preferences)


@pytest.mark.parametrize("energy", [
    -0.2, 1.5, "high", None, True,
    float("nan"), float("inf")
])
def test_invalid_energy(energy):
    preferences = {
        "genre": "pop",
        "mood": "happy",
        "energy": energy
    }

    with pytest.raises(ValueError):
        validate_preferences(preferences)


def test_unsupported_genre_is_valid():
    preferences = {
        "genre": "experimental",
        "mood": "happy",
        "energy": 0.8
    }

    validate_preferences(preferences)


@pytest.mark.parametrize("k", [0, -1, 2.5, "five", True])
def test_invalid_recommendation_count(k):
    with pytest.raises(ValueError):
        validate_k(k)


def test_valid_recommendation_count():
    validate_k(5)


def test_valid_recommendations():
    recommendations = [
        ({"title": "Song A"}, 0.95, "Strong match"),
        ({"title": "Song B"}, 0.75, "Moderate match")
    ]

    validate_recommendations(recommendations)


@pytest.mark.parametrize("score", [
    -0.1, 1.2, "high", float("nan"), float("inf")
])
def test_invalid_recommendation_score(score):
    recommendations = [
        ({"title": "Song A"}, score, "Match")
    ]

    with pytest.raises(ValueError):
        validate_recommendations(recommendations)


def test_incorrect_ranking():
    recommendations = [
        ({"title": "Song A"}, 0.60, "Moderate match"),
        ({"title": "Song B"}, 0.95, "Strong match")
    ]

    with pytest.raises(ValueError):
        validate_recommendations(recommendations)


def test_missing_explanation():
    recommendations = [
        ({"title": "Song A"}, 0.95, "")
    ]

    with pytest.raises(ValueError):
        validate_recommendations(recommendations)


def test_invalid_song_data():
    recommendations = [
        ({}, 0.95, "Strong match")
    ]

    with pytest.raises(ValueError):
        validate_recommendations(recommendations)


def test_empty_recommendations_are_valid():
    validate_recommendations([])