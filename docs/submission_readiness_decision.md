# Submission Readiness Decision

Paper: 10 - Material Memory as a State Variable for Deformable Object Control
Date: 2026-06-12
Decision: workshop-only / revise

## Rationale

The paper has a clear mechanism, a formal non-Markov counterexample, runnable evidence, a history-state baseline, release-probe noise stress, and bounded-action stress. The supported contribution is a representation/control argument: retained material memory can be a task-level state that the robot deliberately writes or erases.

The paper is not ready for a strong main-conference robotics submission because it lacks hardware, high-fidelity deformable physics, a learned memory estimator, and trained recurrent-policy benchmark comparisons. The bounded-action stress also shows that the method depends on safe authority to write memory.

## Terminal Recommendation

Submit only to a workshop or keep revising toward real robot / high-fidelity contact evidence.
