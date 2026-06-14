# Novelty Decision

## Chosen Thesis

**Material memory should be a controlled state variable for deformable-object manipulation, not a nuisance parameter hidden inside geometry, noise, or reset protocols.**

## Why This Survived The Hostile Sweep

The hostile set contains many works on cloth/rope manipulation, learned dynamics, tactile deformation estimation, FEM/differentiable simulation, and hysteresis compensation. The recurring gap is an intervention-level treatment of object memory: identical observed shapes with different retained strain/rest bias can require different control actions, and a robot may need to spend actions to write or erase that hidden state before shape control is possible.

## Central Mechanism

Memory-Augmented Deformable Control (MADC): augment the deformable object state with a retained-memory coordinate or field, estimate it from action-conditioned relaxation, and choose actions that regulate both visible shape error and memory error.

## Final Evidence

The final full-scale pass reports balanced mean final error 0.15452 for geometry-only control, 0.06950 for action-history state, 0.03701 for MADC, and 0.03638 for oracle memory. Spatial memory gives aggregate geometry 0.16380 mean zone error and zone-probe memory 0.03415.

## Paper Direction Rejected

- A bigger vision policy: too close to existing learned deformable-manipulation work.
- A benchmark only: useful later, but not mechanism-changing.
- An uncertainty wrapper: does not identify why geometry is the wrong state.
- An LLM planner: orthogonal to the physical mechanism.
- Reinforcement learning: unnecessary for the core claim and too easy to confuse with policy search.

## Contribution Type

A full-scale simulation/mechanism paper with a formal non-Markov counterexample, a falsification protocol, and controlled evidence. Hardware and high-fidelity deformable simulation are the next evidence layer.
