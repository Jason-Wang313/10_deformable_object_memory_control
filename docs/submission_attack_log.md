# Submission Attack Log

## Paper 10: Material Memory As A State Variable

Date: 2026-06-12
Decision: workshop-only / revise before main-conference submission

## Harsh Attacks

1. The result is a scalar toy simulator, not real deformable manipulation.
   - Response: kept the claim mechanistic; no hardware or benchmark claim is made.
2. Learned recurrent policies might internalize memory.
   - Response: added a no-probe history-state baseline. It improves over geometry-only but does not match probed memory-state control.
3. The release probe may be unrealistically clean.
   - Response: added probe-noise stress; mean error is 0.04752 at sigma 0.20 and 0.05891 at sigma 0.35.
4. Memory-writing overdrive may be unsafe.
   - Response: added bounded-action stress; mean error rises to 0.12190 at action limit 0.4 and 0.17138 at 0.3.
5. Hysteresis and viscoelasticity are old ideas.
   - Response: novelty is narrowed to task-level intervention on object material memory, not first treatment of hysteresis.

## Remaining Non-Recoverable Weaknesses In This Pass

- No hardware validation.
- No real cloth, rope, tissue, or soft-solid dataset.
- No trained recurrent-policy baseline on a standard benchmark.
- No learned memory estimator.
- Damage and safety constraints remain toy action caps.
