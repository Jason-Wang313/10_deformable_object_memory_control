# Claims

## Supported By Final Artifacts

1. Geometry-only state is formally insufficient in a hysteretic object model when two states share visible geometry but have different retained memory.
2. In the final full-scale simulator, adding a material-memory state and write/erase control term reduces final relaxed-shape error relative to geometry-only and action-history baselines.
3. Balanced-profile mean final error is 0.15452 for geometry-only control, 0.06950 for action-history state, 0.03701 for MADC release-probe memory, and 0.03638 for oracle memory.
4. The result is robust across five operating profiles; fast leak and fragile/action-limited profiles are the main harder cases.
5. The memory-state result is not dependent on a numerically perfect probe in this simulator: MADC mean final error is 0.04947 at probe-noise sigma 0.20 and 0.04846 with 30% probe dropout.
6. The controller depends on safe memory-writing authority: mean final error rises to 0.12777 at action limit 0.4 and 0.17872 at action limit 0.3.
7. Spatial memory matters: aggregate-geometry control has mean zone error 0.16380, while zone-probe memory reaches 0.03415.
8. The literature matrix supports the novelty boundary claim that many prior methods model deformable geometry, dynamics, simulation, tactile feedback, or hysteresis, but rarely make object material memory an explicit controllable planner state.

## Unsupported Or Only Partially Supported

1. No hardware experiment is included.
2. No claim is made that the toy constitutive model accurately predicts a specific cloth, rope, tissue, or soft-solid specimen.
3. No claim is made that MADC beats large learned policies on standard deformable-manipulation benchmarks.
4. The literature annotations are heuristic metadata summaries, not full manual close readings of every row.
5. No claim is made that bounded overdrive is safe for real cloth, rope, tissue, or soft objects.

## Claims To Avoid In Submission

- First work on hysteresis in robotics.
- First work on deformable-object manipulation.
- First work to use a latent state for deformable objects.
- Robustness under severe action/safety limits.
- General solution for cloth, rope, tissue, and soft solids.
