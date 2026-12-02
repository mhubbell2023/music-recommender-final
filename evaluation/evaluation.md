

# System Evaluation

## 1. Evaluation Objective

The purpose of this evaluation is to determine whether the enhanced music recommender improves recommendation reliability, communicates limitations, and handles unexpected inputs more effectively than the original system.

Both versions use the same catalog of 18 songs and the same weighted scoring algorithm. This allows the evaluation to isolate the effects of the new reliability mechanism and validation guardrails.

## 2. Evaluation Methodology

The baseline system was evaluated using three predefined user profiles:

- High-Energy Pop
- Chill Lofi
- Intense Rock

Each profile requested five recommendations.

The enhanced system was evaluated using the same three profiles, along with two additional adversarial profiles:

- Unsupported Preferences
- Invalid Energy

The following metrics were used to evaluate system behavior:

- Number of recommendations returned.
- Average match score of returned recommendations.
- Number of weak recommendations returned.
- Number of weak matches rejected.
- Appropriate warning generation.
- Handling of invalid inputs.

## 3. Baseline vs. Enhanced System

| Feature | Baseline | Enhanced |
|---|---|---|
| Weighted recommendation scoring | Yes | Yes |
| Recommendation explanations | Yes | Yes |
| Reliability classification | No | Yes |
| Weak match filtering | No | Yes |
| Insufficient match warnings | No | Yes |
| Input validation | No | Yes |
| Output validation | No | Yes |
| Abstention when no reliable matches exist | No | Yes |
| Graceful handling of invalid inputs | No | Yes |

The baseline system returned the five highest-ranked songs without considering whether their match scores were sufficiently strong.

The enhanced system introduces a minimum match score of 0.60 and returns fewer recommendations when necessary.

## 4. Reliability Thresholds

| Match Score | Reliability | System Behavior |
|---|---|---|
| 0.80 to 1.00 | High | Accept |
| 0.60 to below 0.80 | Moderate | Accept with warning |
| Below 0.60 | Low | Reject |

These thresholds were manually selected to distinguish strong, partial, and weak preference matches.

The reliability classifications represent heuristic preference similarity rather than statistically calibrated confidence probabilities.

## 5. Baseline Evaluation Results

The original system returned five recommendations for each of the three user profiles.

| User Profile | Returned | Average Match Score | Weak Recommendations |
|---|---:|---:|---:|
| High-Energy Pop | 5 | 0.56 | 3 |
| Chill Lofi | 5 | 0.68 | 2 |
| Intense Rock | 5 | 0.54 | 4 |
| Total | 15 | 0.59 | 9 |

Averages were calculated using the displayed recommendation scores and are approximate due to rounding.

Weak recommendations are defined as recommendations with match scores below 0.60.

The baseline returned nine weak recommendations out of fifteen total recommendations, resulting in a weak recommendation rate of 60%.

For example, the Intense Rock profile received recommendations from pop and funk genres despite their limited alignment with the user's preferences.

This demonstrated the need for a mechanism that could reject weak matches instead of always returning a fixed number of recommendations.

## 6. Enhanced Evaluation Results

Each valid profile was evaluated against the complete catalog of 18 songs.

| User Profile | Requested | Returned | Rejected | Average Match Score |
|---|---:|---:|---:|---:|
| High-Energy Pop | 5 | 2 | 16 | 0.83 |
| Chill Lofi | 5 | 3 | 15 | 0.84 |
| Intense Rock | 5 | 1 | 17 | 0.99 |
| Unsupported Preferences | 5 | 0 | 18 | N/A |
| Invalid Energy | 5 | Blocked | N/A | N/A |

Across the four valid profiles, the enhanced system evaluated 72 potential song matches, returned six recommendations, and rejected 66 weak matches.

The invalid energy profile was rejected before recommendation generation.

The enhanced system successfully returned fewer recommendations when insufficient reliable matches were available.

## 7. Quantitative Comparison

The following comparison includes only the three original profiles to maintain consistent evaluation conditions.

| User Profile | Baseline Average | Enhanced Average | Change |
|---|---:|---:|---:|
| High-Energy Pop | 0.56 | 0.83 | +0.27 |
| Chill Lofi | 0.68 | 0.84 | +0.16 |
| Intense Rock | 0.54 | 0.99 | +0.45 |

### Overall Reliability Comparison

| Metric | Baseline | Enhanced |
|---|---:|---:|
| Recommendations requested | 15 | 15 |
| Recommendations returned | 15 | 6 |
| Weak recommendations returned | 9 | 0 |
| Weak recommendation rate | 60% | 0% |
| Insufficient match warnings | 0 | 3 |

The enhanced system eliminated all nine weak recommendations that would have been presented by the baseline system.

Average returned match scores increased for all three profiles.

However, this increase is a direct result of filtering rather than an improvement to the underlying scoring algorithm. The results demonstrate improved control over recommendation outputs but do not independently establish improved real-world recommendation accuracy.

The primary trade-off is reduced recommendation quantity in exchange for stronger preference alignment.

## 8. Adversarial Testing

### Test 1: Unsupported Preferences

Input:

- Genre: experimental
- Mood: mysterious
- Energy: 0.5

Expected behavior:

- Accept the structurally valid input.
- Evaluate the available song catalog.
- Reject recommendations below the minimum threshold.
- Return no recommendations.
- Display an appropriate warning.

Actual behavior:

- All 18 potential matches were rejected.
- Zero recommendations were returned.
- The system displayed the following warning:

> No reliable recommendations found for this profile.

**Result: PASS**

This test demonstrates the system's ability to abstain when the available catalog cannot satisfy the user's preferences.

### Test 2: Invalid Energy

Input:

- Genre: pop
- Mood: happy
- Energy: 1.5

Expected behavior:

- Detect that the energy value is outside the supported range.
- Prevent recommendation generation.
- Display a descriptive validation error.
- Avoid an application crash.

Actual behavior:

- Input validation rejected the energy preference.
- Recommendation generation was prevented.
- The system displayed the following warning:

> Energy must be between 0 and 1.

**Result: PASS**

This test demonstrates that invalid inputs are handled before they can affect recommendation scoring.

## 9. Automated Testing

The enhanced system includes 42 automated test cases covering individual components and end-to-end application behavior.

| Test Category | Test Cases |
|---|---:|
| Recommendation Logic | 3 |
| Reliability Engine | 8 |
| Input and Output Validation | 27 |
| End-to-End Integration | 4 |
| Total | 42 |

The automated tests verify:

- Correct recommendation ranking.
- Recommendation explanation generation.
- Reliability threshold boundaries.
- Weak match filtering.
- Insufficient recommendation warnings.
- Missing and invalid user preferences.
- Invalid recommendation counts.
- Invalid and non-finite match scores.
- Incorrect output ranking.
- Missing recommendation explanations.
- Empty recommendation results.
- End-to-end adversarial profile handling.

Parameterized testing was used to evaluate multiple invalid inputs and numerical edge cases without duplicating test logic.

The complete test suite can be executed using:

`python -m pytest -v`

### Testing During Development

During development, additional tests revealed that the original recommender class contained placeholder ranking and explanation behavior that was not adequately detected by the existing tests.

The implementation was corrected before the reliability mechanism was introduced.

This demonstrated the importance of designing meaningful tests rather than relying only on whether existing tests pass.

## 10. Limitations and Risks

The current evaluation has several limitations:

- The song catalog contains only 18 songs.
- Evaluation uses predefined profiles rather than real users.
- Feature weights are manually selected.
- Reliability thresholds have not been calibrated using user feedback.
- Match scores measure preference similarity rather than actual user satisfaction.
- Exact genre and mood matching may reject otherwise relevant songs.
- Strict filtering may reduce recommendation diversity.
- The system does not learn from listening history or user interactions.

Future evaluation could use a larger catalog, additional user profiles, real user feedback, and experiments with alternative reliability thresholds.

## 11. Conclusion

The enhanced music recommender demonstrates improved reliability through weak match filtering, reliability classification, input validation, output validation, and descriptive warnings.

Compared with the baseline, the enhanced system reduced the weak recommendation rate from 60% to 0% across the three original user profiles.

The adversarial tests also demonstrated that the system can abstain when suitable recommendations are unavailable and reject invalid inputs without crashing.

Although the evaluation does not establish real-world recommendation accuracy, it demonstrates that the implemented reliability mechanisms and guardrails behave as intended.

The project highlights the importance of combining AI-assisted development with automated testing, controlled evaluation, and critical inspection of system outputs.

## 12. Supporting Evidence

- [Baseline Evaluation Results](baseline_results.txt)
- [Enhanced Evaluation Results](enhanced_results.txt)
- [System Architecture](../diagrams/architecture.mmd)
- [Automated Tests](../tests/)
- [Project README](../README.md)
- [Model Card](../model_card.md)
