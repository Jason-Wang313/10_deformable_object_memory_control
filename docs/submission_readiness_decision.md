# Submission Readiness Decision

Paper: 10 - Material Memory as a State Variable for Deformable Object Control
Date: 2026-06-14
Decision: final full-scale current-paper version

## Rationale

The paper now has a clear mechanism, formal non-Markov counterexamples, a 25-page full manuscript, a deterministic full-scale simulator, main profile comparisons, paired aliasing cases, estimator stress, action-authority and damage stress, horizon/write-budget tests, reset-carryover tests, spatial-memory tests, and ablations.

The supported contribution is a representation/control argument: retained material memory can be a task-level state that the robot deliberately writes, erases, or preserves. The paper is not a complete deformable manipulation system and does not include hardware, high-fidelity material simulation, learned memory estimation, or trained recurrent-policy comparisons.

## Terminal Recommendation

Use this as the final version for the scoped state-aliasing and memory-control mechanism claim. For a venue that requires embodied hardware evidence, the next step is a new evidence source rather than more local manuscript hardening.
