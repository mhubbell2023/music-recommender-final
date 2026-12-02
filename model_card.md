
# Model Card — Reliability-Enhanced Music Recommender

## 1. Model Overview

**Model Name:** Reliability-Enhanced Music Recommender

**Original Project:** CodePath Module 3 — Music Recommender Simulation

**Model Type:** Content-based recommendation system

**Implementation:** Python

The system recommends songs based on a user's preferred genre, mood, and energy level. It uses weighted preference scoring to rank songs and generate human-readable explanations.

The enhanced version introduces reliability filtering, input and output validation, and warning mechanisms to improve the transparency and predictability of recommendations.

The system uses a deterministic scoring algorithm rather than a trained machine learning model.

## 2. Intended Use

The system is intended to demonstrate content-based recommendation techniques and reliability mechanisms in a small-scale educational prototype.

Appropriate uses include:

- Recommending songs based on predefined musical preferences.
- Demonstrating explainable recommendation scoring.
- Exploring reliability filtering and abstention.
- Evaluating AI system behavior under unexpected inputs.

The system is not intended to serve as a production-level music recommendation platform.

## 3. Data and Model Inputs

The system uses a CSV catalog containing 18 songs.

Available song attributes include:

- Song title and artist
- Genre
- Mood
- Energy
- Tempo
- Valence
- Danceability
- Acousticness

The current recommendation algorithm uses genre, mood, and energy.

| Input Feature | Weight |
|---|---:|
| Genre | 40% |
| Mood | 30% |
| Energy | 30% |

The system does not collect personal information, listening histories, or demographic data.

## 4. Model Outputs

The system produces ranked song recommendations containing:

- Song title and artist.
- Match score between 0 and 1.
- Reliability classification.
- Explanations of preference matches and mismatches.

It also produces a reliability summary containing the number of accepted recommendations, rejected weak matches, average accepted match score, and relevant warnings.

When no recommendations meet the minimum threshold, the system abstains.

## 5. Reliability and Guardrails

The enhanced system uses the following reliability thresholds:

| Match Score | Reliability | Behavior |
|---|---|---|
| 0.80 to 1.00 | High | Accept |
| 0.60 to below 0.80 | Moderate | Accept with warning |
| Below 0.60 | Low | Reject |

These classifications are based on heuristic preference similarity scores and should not be interpreted as calibrated confidence probabilities.

Additional guardrails include:

- Validation of required preference fields.
- Rejection of invalid or non-finite energy values.
- Validation of recommendation counts.
- Verification of output score ranges.
- Verification of recommendation ranking.
- Checks for missing song titles and explanations.
- Descriptive errors and warnings.

These mechanisms improve system predictability and prevent certain invalid or weak outputs from being presented.

## 6. Evaluation and Performance

The baseline and enhanced systems were evaluated using the same catalog and weighted scoring algorithm.

| Metric | Baseline | Enhanced |
|---|---:|---:|
| Recommendations returned | 15 | 6 |
| Weak recommendations returned | 9 | 0 |
| Weak recommendation rate | 60% | 0% |

The enhanced system successfully filtered all recommendations below the selected minimum threshold across the three original profiles.

Two additional adversarial profiles were evaluated.

| Test Scenario | Expected Behavior | Result |
|---|---|---|
| Unsupported genre and mood | Abstain and display a warning | PASS |
| Invalid energy value of 1.5 | Reject input without crashing | PASS |

The project includes 42 automated test cases covering recommendation logic, reliability filtering, validation, and end-to-end integration.

Detailed results are available in [System Evaluation](evaluation/evaluation.md).

The evaluation demonstrates improved output control but does not establish improved recommendation accuracy based on real user satisfaction.

## 7. Limitations and Potential Bias

### Limited Dataset

The catalog contains only 18 songs, which limits the variety of recommendations available.

Users whose musical preferences are underrepresented in the catalog may receive fewer recommendations or no recommendations at all.

### Feature Selection

The system uses only genre, mood, and energy when calculating match scores.

Other potentially useful characteristics, such as tempo, acousticness, and danceability, are available but are not currently incorporated into the scoring algorithm.

### Exact Matching

Genre and mood comparisons rely on exact matches. Related genres may therefore receive lower scores despite having similar musical characteristics.

For example, indie pop may be treated as a genre mismatch for a user who prefers pop.

### Heuristic Reliability Thresholds

The reliability thresholds were manually selected and have not been calibrated using real user feedback.

A high match score does not guarantee that a user will enjoy a recommended song.

### Recommendation Diversity

Strict filtering may exclude songs outside a user's established preferences, reducing opportunities for musical discovery.

### Lack of Personalization Over Time

The system does not learn from listening history, likes, skips, or other user interactions.

### Evaluation Limitations

The system was evaluated using predefined profiles rather than real-world user studies.

Additional testing with a larger catalog and real users would be necessary before considering production deployment.

## 8. Responsible AI and Human Oversight

The system is designed to communicate its limitations rather than present every recommendation as equally suitable.

Reliability labels, explanations, and warnings allow users to understand why recommendations were selected and where preference mismatches exist.

The system can also abstain when it cannot identify suitable recommendations.

However, human judgment remains important when evaluating whether a recommendation is genuinely useful. Automated tests and match scores cannot fully measure subjective musical preferences.

## 9. AI Collaboration Reflection

### How I Collaborated With AI

I used AI throughout the development process to help plan the project extension, review existing code, implement new features, generate automated tests, debug issues, and prepare documentation.

Rather than generating the entire project at once, I worked incrementally. I reviewed suggested changes, implemented individual components, ran automated tests, inspected application outputs, and committed changes throughout development.

This approach helped me understand how the individual components worked together and made it easier to identify problems before moving on to additional features.

### AI Suggestion I Accepted

One AI suggestion I accepted was separating the reliability mechanism and validation guardrails into independent Python modules.

This allowed the original recommendation algorithm to remain largely unchanged while introducing additional functionality around it.

I accepted this suggestion because it improved modularity, maintainability, and testability. It also made it possible to compare the baseline and enhanced systems without changing the underlying scoring algorithm.

### AI Suggestion I Revised

During development, I reviewed the original recommendation implementation and the existing automated tests.

The initial tests were too permissive because they checked whether a recommendation or explanation was returned without sufficiently verifying its correctness.

Rather than accepting passing tests as evidence that the implementation was correct, I strengthened the tests to verify ranking order and meaningful explanations.

The improved tests exposed placeholder behavior in the original recommender class. I then corrected the implementation and verified that the updated tests passed.

This experience reinforced the importance of revising AI-assisted implementations and testing strategies when they do not provide sufficient evidence of correctness.

### How I Verified AI-Generated Work

I verified the implementation through:

- Automated unit tests.
- Parameterized edge-case tests.
- End-to-end integration tests.
- Manual inspection of recommendation outputs.
- Baseline and enhanced system comparisons.
- Adversarial input testing.

These methods helped ensure that the generated code behaved as intended rather than simply appearing correct.

### What I Learned About Responsible AI

This project reinforced that AI-generated code and AI system outputs should not automatically be trusted.

One of the most important lessons was that a system should recognize when it cannot produce a suitable result. Returning fewer recommendations with clear warnings can be more appropriate than presenting weak results simply to satisfy a requested output count.

I also learned that reliability measurements must be interpreted carefully. Although filtering increased average recommendation scores, this does not prove that users would enjoy the recommendations more.

Responsible AI development requires meaningful evaluation, transparent communication of limitations, and human oversight throughout the development process.

## 10. Future Improvements

Potential future improvements include:

- Expanding the song catalog.
- Incorporating additional musical attributes.
- Supporting similarity between related genres.
- Collecting real user feedback.
- Calibrating reliability thresholds.
- Improving recommendation diversity.
- Evaluating performance across a wider variety of user preferences.

These improvements would help address the limitations of the current prototype.

## 11. Supporting Documentation

- [Project README](README.md)
- [System Architecture](diagrams/architecture.mmd)
- [Detailed Evaluation](evaluation/evaluation.md)
- [Baseline Results](evaluation/baseline_results.txt)
- [Enhanced Results](evaluation/enhanced_results.txt)
- [Automated Tests](tests/)
