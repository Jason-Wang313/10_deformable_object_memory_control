# Reviewer Attacks

## Likely Attacks And Honest Responses

1. **This is just hysteresis compensation.** Response: hysteresis compensation is related and hostile; the defended novelty is object-level material memory as a task state that changes reachable manipulation outcomes, not merely actuator compensation.
2. **The experiments are toy simulations.** Response: correct. The paper should be judged as a mechanism and counterexample paper unless hardware evidence is added.
3. **Learned recurrent policies could internalize memory.** Response: possible; v2 adds a no-probe history-state proxy that reduces mean error to 0.06364 but remains worse than probed memory-state control at 0.03781. This is not a substitute for trained recurrent benchmark comparisons.
4. **The memory variable is hand-designed.** Response: yes; that is intentional for isolating the physical mechanism. Real systems need richer observers.
5. **The literature sweep is automated.** Response: yes. It is useful for boundary finding, but final related work should be manually tightened before submission.
6. **No benchmark comparison.** Response: accepted. The contribution is not a benchmark result and should not be oversold.
7. **Memory can be seen as another latent state.** Response: the paper must emphasize controllability and intervention tests: actions can write/erase memory, and identical geometry requires different actions.
8. **The controller may overdrive and damage objects.** Response: v2 adds a bounded-action stress. MADC remains strong at action limit 0.8, degrades at 0.6, and loses the geometry-only advantage by action limit 0.3. Real deployment needs stress/damage constraints.
9. **The release probe is unrealistically clean.** Response: v2 adds Gaussian probe-noise stress. Mean final error rises from 0.0378 clean to 0.0475 at sigma 0.20 and 0.0589 at sigma 0.35 in the scalar simulator.

## Closest Hostile Titles From The Selected Bibliography

- Keypoint-Based Planar Bimanual Shaping of Deformable Linear Objects Under Environmental Constraints With Hierarchical Action Framework
- Robotic Manipulation of Sperm as a Deformable Linear Object
- Real-to-Sim Deformable Object Manipulation: Optimizing Physics Models with Residual Mappings for Robotic Surgery
- Review of soft fluidic actuators: classification and materials modeling analysis
- Manipulating deformable objects by interleaving prediction, planning, and control
- TWISTER Hand: Underactuated Robotic Gripper Inspired by Origami Twisted Tower
- Embedded real-time objects hardness classification for robotic grippers
- Soft Robotic Grippers
