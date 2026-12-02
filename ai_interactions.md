
# AI Development Interactions

## Overview

Throughout this project, I used ChatGPT as an AI development assistant to support planning, implementation, debugging, testing, evaluation, and documentation.

I followed an incremental development process, reviewing suggested changes, running tests, inspecting outputs, and committing changes to GitHub throughout development.

The following interactions summarize significant examples of AI-assisted development.

## Interaction 1: Project Planning

**Objective:** Identify a meaningful extension to the original music recommender.

**AI Suggestion:** Introduce a reliability mechanism that filters weak recommendations, classifies match scores, and communicates when insufficient suitable recommendations are available.

**My Decision:** Accepted the suggestion because it addressed a limitation of the original system without unnecessarily expanding the project scope.

**Outcome:** Established recommendation reliability as the primary project extension.

## Interaction 2: Reviewing the Original Implementation

**Objective:** Verify that the existing recommendation system worked correctly before adding new functionality.

**AI Suggestion:** Review the recommender class and strengthen the existing automated tests to verify actual ranking and explanation behavior.

**My Decision:** Implemented stronger assertions and tested the existing implementation before making corrections.

**Outcome:** Two tests initially failed, revealing placeholder behavior in the original recommender class. The implementation was corrected, and the tests subsequently passed.

## Interaction 3: Implementing the Reliability Engine

**Objective:** Prevent weak recommendations from being presented to users.

**AI Suggestion:** Create a separate reliability module with match score thresholds, recommendation filtering, reliability classifications, and warning generation.

**My Decision:** Accepted the modular approach and retained the original weighted scoring algorithm.

**Outcome:** The system successfully filtered weak recommendations and returned fewer results when necessary.

## Interaction 4: Adding Validation Guardrails

**Objective:** Improve the system's handling of unexpected inputs and invalid outputs.

**AI Suggestion:** Implement input and output validation in a separate module and use parameterized tests to cover numerical edge cases.

**My Decision:** Accepted the suggestion and integrated validation before recommendation generation and both before and after reliability filtering.

**Outcome:** Invalid energy values were rejected, and malformed recommendation outputs could be detected before presentation.

## Interaction 5: Debugging Integration Issues

**Objective:** Resolve syntax errors after integrating validation and adversarial profiles into the main application.

**AI Suggestion:** Correct a missing dictionary comma and inconsistent indentation in main.py.

**My Decision:** Reviewed the corrected file and reran the application.

**Outcome:** All five demonstration profiles executed successfully, including unsupported preferences and invalid energy scenarios.

## Interaction 6: Evaluating System Reliability

**Objective:** Measure the impact of the reliability mechanism.

**AI Suggestion:** Compare baseline and enhanced results using the same song catalog, scoring algorithm, and original user profiles.

**My Decision:** Preserved the original terminal output and documented the enhanced results using structured Markdown tables.

**Outcome:** The weak recommendation rate decreased from 60% to 0% across the three original profiles.

I recognized that this improvement resulted from filtering and did not independently demonstrate improved real-world recommendation accuracy.

## Interaction 7: Managing Project Scope

**Objective:** Determine whether additional implementation was necessary.

**AI Suggestion:** Complete end-to-end integration testing and avoid introducing unnecessary features once the core reliability functionality was working.

**My Decision:** Focused on testing, evaluation, architecture documentation, and submission preparation instead of continuing to expand the application.

**Outcome:** Maintained a manageable project scope with a functional and thoroughly tested recommendation pipeline.

## Verification of AI-Assisted Work

AI-generated suggestions were verified through:

- Automated unit tests.
- Parameterized validation tests.
- End-to-end integration tests.
- Manual inspection of application outputs.
- Baseline and enhanced evaluation.
- Adversarial input testing.
- Incremental Git commits.

## Summary

AI assistance accelerated development and helped identify implementation issues, but testing and evaluation remained necessary to verify correctness.

The most important lesson was that AI-generated code should not be accepted solely because it appears correct or passes basic tests. Meaningful assertions, unexpected inputs, and careful inspection of outputs are necessary to establish reliable system behavior.

Additional responsible-AI reflection is available in [model_card.md](model_card.md).

