# Submission Attack Log

## Paper 10: Material Memory as a State Variable for Deformable Object Control

Date: 2026-06-14
Decision: final full-scale current-paper version

## Harsh Attacks

1. The evidence is not hardware.
   - Response: kept the claim as a state-aliasing and memory-control mechanism claim; hardware validation is explicitly future work.
2. The simulator is simplified.
   - Response: added five material families, five profiles, spatial memory, reset carryover, estimator stress, action authority, and ablations to broaden the mechanism test.
3. Hysteresis is not new.
   - Response: positioned novelty as task-level retained object memory with write/erase actions, not first hysteresis model.
4. Learned recurrent policies may solve this.
   - Response: included action-history state as a proxy and stated trained recurrent benchmarks remain future work.
5. The probe estimator may be unrealistic.
   - Response: added noise, bias, dropout, and calibration stresses and framed probing as an intervention target, not a deployed perception stack.
6. Memory writing may damage objects.
   - Response: added action/damage metrics and showed authority/damage boundaries.

## Remaining Non-Recoverable Weaknesses In This Pass

- No real robot or high-fidelity deformable physics evidence.
- No learned vision/tactile/force memory estimator.
- No trained recurrent-policy benchmark comparison.
- Damage metric is only a proxy.

## Artifact Hardening Note

The 2026-06-21 export explicitly matches the visible VLA-v4 boxed-link convention:
green citation/URL boxes, red internal-reference boxes, one-point borders, and no
cyan link boxes in the audited final PDF.
