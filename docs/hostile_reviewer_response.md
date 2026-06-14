# Hostile Reviewer Response

We agree that the paper should not be read as a complete real-robot deformable manipulation system. The contribution is narrower: retained material memory can be a task-level state variable, and a robot may need to estimate and regulate it rather than treating it as process noise behind visible geometry.

The strongest final result is the balanced full-scale comparison. Geometry-only control has mean final relaxed-shape error 0.15452. Action-history state reaches 0.06950, showing that history helps. MADC release-probe memory reaches 0.03701, nearly matching oracle memory at 0.03638. This isolates the value of an initial memory-sensitive observation plus explicit memory-writing control.

The full-scale pass also adds hard boundaries. Probe noise sigma 0.20 gives mean error 0.04947, and 30% probe dropout gives 0.04846. Action authority is more severe: at action limit 0.4, mean error rises to 0.12777. Spatial memory shows the same state-aliasing problem at zone level: aggregate geometry has mean zone error 0.16380, while zone-probe memory reaches 0.03415.

The paper should therefore be judged as a mechanism and falsification protocol. A stronger future version would measure retained memory on real cloth, rope, cable, or soft objects; learn a memory estimator from vision/touch/force; compare against trained recurrent policies; and enforce real damage constraints.
