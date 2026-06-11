# Novelty Boundary Map

## Boundary

| Prior family | Already covers | Boundary left for this paper |
|---|---|---|
| Visual/shape servoing | Feedback on observed geometry, features, contours, or keypoints | Same geometry can hide different material memory, so geometry feedback is not a complete state |
| Learned latent dynamics | Data-driven prediction or policies for deformable objects | Latent states are usually optimized for prediction, not explicitly controllable material memory with write/erase actions |
| FEM/differentiable simulation | Physically parameterized deformation under contact | Parameters are usually fixed over an episode; retained history is not promoted to a planner state |
| Soft-robot hysteresis control | Compensation of actuator/material hysteresis in a robot body | Often actuator-centric or local; does not solve deformable-object manipulation where the object memory changes task reachability |
| Reset/benchmark protocols | Reinitialization for fair trials | Treat memory as nuisance to remove, not a state to exploit or regulate |
| Tactile deformation estimation | Local contact/force state estimation | Local signals alone may not identify global retained strain or rest-shape drift |

## Novel Boundary

The intended contribution is narrow: a control formulation in which material memory is part of the object state, has explicit dynamics, changes reachable actions, and is deliberately shaped by robot actions. The paper is not claiming first use of hysteresis, first deformable manipulation, first latent-state control, or first simulation of viscoelasticity.

## Non-Novel Claims To Avoid

- Do not claim that deformable objects need memory in all tasks.
- Do not claim superiority to large learned policies on real benchmarks.
- Do not claim a complete constitutive law for cloth, rope, tissue, or soft solids.
- Do not claim hardware validation.
- Do not claim that all prior latent-state models are memoryless; the defensible point is that they rarely make material memory an explicit controllable state with intervention tests.
