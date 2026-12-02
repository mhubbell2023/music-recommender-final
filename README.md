
# Music Recommender — Reliability-Enhanced Recommendation System

## Project Summary

This project is a content-based music recommendation system that recommends songs based on a user's preferred genre, mood, and energy level. It introduces reliability filtering and validation guardrails to prevent weak recommendations from being presented without consideration of their relevance.

The goal is to demonstrate how AI systems can become more reliable, transparent, and predictable by evaluating their outputs and recognizing when they cannot provide suitable results.

## Original CodePath Project

**Module 3: Music Recommender Simulation**

The original project introduced content-based recommendation systems by using song attributes and user preferences to calculate weighted match scores. It ranked songs according to their similarity to a user's preferences and provided explanations for each recommendation. However, the original system returned a fixed number of recommendations regardless of how closely they matched the user's preferences.

## Project Extension

The primary extension is a recommendation reliability engine supported by input and output validation guardrails.

New capabilities include:

- Reliability classification for individual recommendations.
- Automatic filtering of weak recommendations.
- Warnings when insufficient reliable matches are available.
- Abstention when no suitable recommendations exist.
- Input and output validation.
- Graceful handling of invalid preferences.
- Expanded automated testing.
- Baseline and enhanced system evaluation.

## Architecture Overview

```mermaid
flowchart TD
    A[User Preferences] --> B[Input Validation]
    B --> C{Valid Input?}
    C -->|No| D[Validation Error]
    C -->|Yes| E[Recommendation Engine]
    F[Song Catalog CSV] --> E
    E --> G[Weighted Scoring and Ranking]
    G --> H[Ranked Output Validation]
    H --> I[Reliability Engine]
    I --> J[Filter Weak Matches]
    J --> K[Final Output Validation]
    K --> L[Recommendation Report]
    L --> M[Ranked Songs and Explanations]
    L --> N[Reliability Labels and Warnings]
    H -->|Invalid Output| D
    K -->|Invalid Output| D
```

The system first validates user preferences before passing them to the recommendation engine. The engine evaluates songs from the CSV catalog, calculates weighted match scores, and ranks the results.

The ranked outputs are validated before being passed to the reliability engine, which filters weak matches and generates warnings. The final recommendations are validated again before being displayed to the user.

The architecture separates responsibilities into four primary modules:

| Module | Responsibility |
|---|---|
| `recommender.py` | Song loading, scoring, ranking, and explanations. |
| `reliability.py` | Reliability classification, filtering, and warnings. |
| `validation.py` | Input and output validation guardrails. |
| `main.py` | Coordinates the pipeline and displays results. |

Architecture source: [architecture.mmd](diagrams/architecture.mmd)

## Setup Instructions

### Prerequisites

- Python 3
- Git
- pytest for automated testing

### 1. Clone the Repository

Clone this repository using Git and navigate to the project directory.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install Testing Dependencies

```bash
python -m pip install pytest
```

### 5. Run the Application

From the project root directory:

```bash
python -m src.main
```

The application automatically evaluates five predefined user profiles, including normal and adversarial scenarios.

### 6. Run Automated Tests

```bash
python -m pytest -v
```

## Sample Interactions

The following examples are abbreviated from actual application outputs.

### Example 1: High-Energy Pop

Input:

```python
{
    "genre": "pop",
    "mood": "happy",
    "energy": 0.9
}
```

Output:

```text
1. Sunrise City — Neon Echo
   Score: 0.98
   Reliability: High

2. Gym Hero — Max Pulse
   Score: 0.69
   Reliability: Moderate

Recommendations returned: 2
Weak matches rejected: 16
Average match score: 0.83

Warning: Only 2 of 5 requested recommendations
met the minimum score.

Warning: Some recommendations only partially
match your preferences.
```

The system returns two suitable recommendations instead of forcing five results.

### Example 2: Unsupported Preferences

Input:

```python
{
    "genre": "experimental",
    "mood": "mysterious",
    "energy": 0.5
}
```

Output:

```text
Recommendations returned: 0
Weak matches rejected: 18
Average match score: 0.00

Warning: No reliable recommendations found
for this profile.
```

The system recognizes that the available catalog cannot adequately satisfy the user's preferences and abstains from recommending weak matches.

### Example 3: Invalid Energy

Input:

```python
{
    "genre": "pop",
    "mood": "happy",
    "energy": 1.5
}
```

Output:

```text
Invalid Energy — Validation Error

Warning: Energy must be between 0 and 1.
```

The input validation guardrail prevents invalid preferences from reaching the recommendation engine.

## Design Decisions

### Weighted Content-Based Scoring

The recommendation algorithm uses three features:

| Feature | Weight |
|---|---:|
| Genre | 40% |
| Mood | 30% |
| Energy | 30% |

Genre receives the highest weight because it represents the user's primary musical preference. Mood and energy provide additional context for determining recommendation relevance.

The weighted scoring approach was retained because it is interpretable, computationally inexpensive, and appropriate for a small song catalog.

### Reliability Thresholds

| Match Score | Reliability | Behavior |
|---|---|---|
| 0.80 to 1.00 | High | Accept |
| 0.60 to below 0.80 | Moderate | Accept with warning |
| Below 0.60 | Low | Reject |

A minimum threshold of 0.60 was selected to allow partial matches while rejecting weaker recommendations.

The main trade-off is that users may receive fewer recommendations. However, the system prioritizes preference alignment over returning a fixed number of results.

These thresholds are heuristic design decisions and do not represent statistically calibrated confidence probabilities.

### Modular Architecture

Recommendation logic, reliability evaluation, and validation were separated into independent modules to improve maintainability and testability.

This allows individual components to be modified and tested without requiring major changes to the rest of the application.

### Validation Guardrails

Input validation prevents malformed preferences from entering the recommendation pipeline. Output validation checks score ranges, ranking order, song title information, and recommendation explanations.

Validation occurs both before and after reliability filtering to reduce the risk of invalid outputs being presented to the user.

## Testing Summary

The project includes 42 automated test cases.

| Test Category | Test Cases |
|---|---:|
| Recommendation Logic | 3 |
| Reliability Engine | 8 |
| Input and Output Validation | 27 |
| End-to-End Integration | 4 |
| Total | 42 |

### What Worked

- Recommendations were correctly ranked by match score.
- Weak recommendations were successfully filtered.
- Reliability warnings were generated appropriately.
- Unsupported preferences resulted in abstention.
- Invalid energy values were rejected without crashing.
- Individual components worked together through the complete recommendation pipeline.

### What Did Not Work Initially

During development, stronger automated tests revealed that the original recommender class contained placeholder ranking and explanation behavior.

The existing tests were not sufficiently strict to detect these problems. After adding more meaningful assertions, the issues were identified and corrected.

### What I Learned

Passing existing tests does not necessarily mean that a system is behaving correctly. Tests must verify meaningful behavior and include unexpected inputs, boundary conditions, and failure scenarios.

Parameterized testing also made it possible to evaluate numerous edge cases without duplicating test functions.

## Evaluation Results

The baseline and enhanced systems were evaluated using the same catalog of 18 songs and the same weighted scoring algorithm.

| User Profile | Baseline Avg. Score | Enhanced Avg. Score | Baseline Returned | Enhanced Returned |
|---|---:|---:|---:|---:|
| High-Energy Pop | 0.56 | 0.83 | 5 | 2 |
| Chill Lofi | 0.68 | 0.84 | 5 | 3 |
| Intense Rock | 0.54 | 0.99 | 5 | 1 |

Baseline averages are approximate because they were calculated using displayed scores.

| Metric | Baseline | Enhanced |
|---|---:|---:|
| Recommendations returned | 15 | 6 |
| Weak recommendations returned | 9 | 0 |
| Weak recommendation rate | 60% | 0% |

The enhanced system successfully eliminated recommendations below the selected minimum threshold across the three original profiles.

The increase in average match scores resulted from filtering rather than improvements to the underlying scoring algorithm. These results demonstrate improved output control but do not independently establish improved real-world recommendation accuracy.

Additional evaluation evidence:

- [Detailed Evaluation](evaluation/evaluation.md)
- [Baseline Results](evaluation/baseline_results.txt)
- [Enhanced Results](evaluation/enhanced_results.txt)

## Technologies Used

- Python
- pytest
- CSV data storage
- Mermaid
- Git and GitHub

## Reflection

This project taught me that building an AI system involves more than generating predictions or recommendations. It is equally important to evaluate outputs, recognize limitations, and handle situations where the system cannot produce a suitable result.

Through incremental development and testing, I learned how reliability mechanisms and validation guardrails can improve system behavior without requiring a more complex recommendation algorithm. I also reinforced the importance of verifying AI-generated code and ensuring that outputs make sense before accepting them.

A more detailed responsible-AI reflection, including AI collaboration decisions and system limitations, is available in the [Model Card](model_card.md).


## Reproducible Execution Evidence

The following commands reproduce the system's demonstration
and automated testing results.

### Run the Recommendation System

```powershell
python -m src.main
```

This command evaluates five predefined user profiles,
including normal preferences, unsupported preferences,
and invalid inputs.

### Run Automated Tests

```powershell
python -m pytest -v
```

The test suite contains 42 automated test cases covering
recommendation logic, reliability filtering, validation
guardrails, and end-to-end integration.

### Reproduce Evaluation Logs

```powershell
python -m src.main | Out-File -Encoding utf8 evaluation/enhanced_results.txt
```

### Verified System Behavior

| Input Scenario | Expected Behavior | Actual Result | Status |
|---|---|---|---|
| High-Energy Pop | Return suitable matches | 2 recommendations returned | PASS |
| Chill Lofi | Return suitable matches | 3 recommendations returned | PASS |
| Intense Rock | Return limited suitable matches | 1 recommendation returned | PASS |
| Unsupported Preferences | Abstain and warn the user | 0 recommendations returned | PASS |
| Invalid Energy (1.5) | Reject invalid input | Validation error displayed | PASS |

The sample interactions above provide the corresponding
inputs and recommendation outputs.

Complete execution evidence:

- [Baseline Execution Log](evaluation/baseline_results.txt)
- [Enhanced Execution Log](evaluation/enhanced_results.txt)
- [Detailed Evaluation Results](evaluation/evaluation.md)
- [Automated Test Results](evaluation/test_results.txt)

## Portfolio Reflection: What This Project Says About Me as an AI Engineer

This project demonstrates my ability to take an existing AI system, identify its limitations, and implement meaningful improvements through a structured software engineering process. Rather than focusing only on adding features, I prioritized reliability, explainability, validation, and testing. I used AI as a development assistant while maintaining responsibility for verifying the implementation and evaluating its outputs. Through incremental development, automated testing, and quantitative evaluation, I demonstrated my ability to build AI systems that are not only functional but also transparent, maintainable, and capable of recognizing their limitations.

## Acknowledgments

This project extends the CodePath Module 3 Music Recommender Simulation and was developed as an applied AI final project.




