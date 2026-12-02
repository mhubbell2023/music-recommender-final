
from src.reliability import (
    classify_reliability,
    evaluate_recommendations
)


def make_recommendations():
    return [
        ({"title": "Strong Match"}, 0.95, "Strong match"),
        ({"title": "Moderate Match"}, 0.70, "Partial match"),
        ({"title": "Weak Match"}, 0.35, "Weak match")
    ]


def test_reliability_classification():
    assert classify_reliability(0.95) == "High"
    assert classify_reliability(0.70) == "Moderate"
    assert classify_reliability(0.35) == "Low"


def test_reliability_threshold_boundaries():
    assert classify_reliability(0.80) == "High"
    assert classify_reliability(0.60) == "Moderate"
    assert classify_reliability(0.59) == "Low"


def test_weak_recommendations_are_filtered():
    report = evaluate_recommendations(
        make_recommendations(), k=3
    )

    assert len(report.recommendations) == 2
    assert report.rejected_count == 1
    assert all(
        rec[1] >= 0.60 for rec in report.recommendations
    )


def test_insufficient_recommendations_warning():
    report = evaluate_recommendations(
        make_recommendations(), k=5
    )

    assert any(
        "Only 2 of 5" in warning
        for warning in report.warnings
    )


def test_no_reliable_recommendations():
    recommendations = [
        ({"title": "Weak Match"}, 0.25, "Poor match")
    ]

    report = evaluate_recommendations(recommendations)

    assert len(report.recommendations) == 0
    assert report.rejected_count == 1
    assert report.average_score == 0.0
    assert "No reliable recommendations" in report.warnings[0]


def test_average_score():
    report = evaluate_recommendations(
        make_recommendations()
    )

    assert abs(report.average_score - 0.825) < 0.0001


def test_custom_minimum_score():
    report = evaluate_recommendations(
        make_recommendations(), min_score=0.80
    )

    assert len(report.recommendations) == 1
    assert report.rejected_count == 2


def test_empty_recommendations():
    report = evaluate_recommendations([])

    assert report.recommendations == []
    assert report.average_score == 0.0
    assert len(report.warnings) > 0