# Hostile Reviewer Response

The current paper should be judged as a mechanism and counterexample, not as a deployment-ready deformable-manipulation system. The central claim is that visible geometry can be non-Markov when retained material memory changes future relaxed shape.

The v2 experiments make the main boundary sharper. Geometry-only control has mean final relaxed-shape error 0.14627. A no-probe history-state controller reaches 0.06364, showing that action history is useful. The release-probed memory-state controller reaches 0.03781, showing the value of estimating and deliberately regulating retained memory.

The release probe is not assumed perfect: with Gaussian probe noise, mean final error is 0.04752 at sigma 0.20 and 0.05891 at sigma 0.35. The more serious limitation is action authority. When the action limit is reduced, mean error rises to 0.12190 at limit 0.4 and 0.17138 at limit 0.3. This confirms that MADC requires safe memory-writing actions.

The paper still lacks hardware, learned perception, high-fidelity deformable physics, and trained recurrent-policy comparisons. A main-conference version needs those additions.
