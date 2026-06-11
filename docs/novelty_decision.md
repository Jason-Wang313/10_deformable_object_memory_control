# Novelty Decision

## Chosen Thesis

**Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance parameter hidden inside geometry, noise, or reset protocols.**

## Why This Survived The Hostile Sweep

The 100-paper hostile set contains many works on cloth/rope manipulation, learned dynamics, tactile deformation estimation, FEM/differentiable simulation, and hysteresis compensation. The recurring gap is an intervention-level treatment of object memory: identical observed shapes with different retained strain/rest bias require different control actions, and a robot may need to spend actions to write or erase that hidden state before shape control is possible.

## Central Mechanism

Memory-Augmented Deformable Control (MADC): augment the deformable object state with a low-dimensional retained-memory coordinate, estimate it from action-conditioned relaxation, and choose actions that regulate both visible shape error and memory error. The minimal theory is a Markov repair: geometry-only state is non-Markov under hysteresis, while geometry plus memory restores a controlled transition model in the toy constitutive system.

## Paper Direction Rejected

- A bigger vision policy: too close to existing learned deformable-manipulation work.
- A benchmark only: useful, but forbidden and not mechanism-changing.
- An uncertainty wrapper: does not identify why geometry is the wrong state.
- An LLM planner: orthogonal to the physical mechanism.
- Reinforcement learning: unnecessary for the core claim and too easy to confuse with policy search.

## Evidence Required

1. A formal counterexample showing geometry-only control is non-Markov when material memory changes future response.
2. A runnable simulator where identical visible states with different memory require different actions.
3. A memory-aware controller that improves final shape error and reduces overshoot without relying on larger models, RL, or extra datasets.
