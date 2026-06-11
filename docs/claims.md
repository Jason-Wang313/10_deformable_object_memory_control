# Claims

## Supported By Current Artifacts

1. Geometry-only state is formally insufficient in a hysteretic object model when two states share visible geometry but have different retained memory.
2. In the provided toy simulator, adding a material-memory state and write/erase control term reduces final relaxed-shape error relative to a geometry-only controller.
3. The current run reports mean final error 0.14627 for geometry-only control and 0.03781 for memory-state control, a relative reduction of 0.7415.
4. The literature matrix supports the novelty boundary claim that many prior methods model deformable geometry, dynamics, simulation, tactile feedback, or hysteresis, but rarely make object material memory an explicit controllable planner state.

## Unsupported Or Only Partially Supported

1. No hardware experiment is included.
2. No claim is made that the toy constitutive model accurately predicts a specific cloth, rope, tissue, or soft-solid specimen.
3. No claim is made that MADC beats large learned policies on standard deformable-manipulation benchmarks.
4. The literature annotations are heuristic metadata summaries, not full manual close readings of every one of the 1000+ rows.

## Claims To Avoid In Submission

- First work on hysteresis in robotics.
- First work on deformable-object manipulation.
- First work to use a latent state for deformable objects.
- General solution for cloth, rope, tissue, and soft solids.
