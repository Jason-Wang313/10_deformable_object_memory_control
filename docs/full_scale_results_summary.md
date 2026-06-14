# Full-Scale Results Summary

The balanced-profile final pass reports mean final relaxed-shape error 0.15452 for geometry-only control, 0.06950 for action-history state, 0.03701 for MADC release-probe memory, and 0.03638 for oracle memory.

MADC remains useful in the high-memory profile with mean final error 0.02920. The fragile/action-limited profile is the main boundary, with MADC mean final error 0.05651.

Estimator stress: at probe noise sigma 0.20, MADC mean final error is 0.04947; with 30% probe dropout, mean final error is 0.04846.

Action-authority stress: at action limit 0.4, MADC mean final error rises to 0.12777.

Spatial memory: aggregate-geometry control has mean zone error 0.16380; zone-probe memory has mean zone error 0.03415.
