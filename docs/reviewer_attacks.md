# Reviewer Attacks

1. **This is only a toy simulator.**
   - Fair for deployment claims. The paper is positioned as a mechanism test for state aliasing and memory control, not as a hardware result.
2. **Hysteresis and viscoelasticity are old.**
   - Correct. The paper does not claim first hysteresis model; it claims retained object memory should be an explicit controllable manipulation state.
3. **Learned recurrent policies could internalize memory.**
   - Possible. The final pass includes an action-history baseline at 0.06950 mean error, but MADC reaches 0.03701 by probing initial memory. A trained recurrent benchmark remains future work.
4. **A latent dynamics model could solve this.**
   - Possibly, if it represents retained memory and plans actions that write or erase it. The explicit contribution is the intervention-level state/control formulation and failure tests.
5. **The release probe is too clean.**
   - The final pass adds probe noise, bias, dropout, and calibration stresses. MADC remains useful at sigma 0.20 and 30% dropout, but high noise degrades it.
6. **The controller may damage objects.**
   - Correct. The action/damage suite and high-yield ablation expose this boundary. Real deployment needs force, stress, and damage constraints.
7. **Geometry is still necessary.**
   - Agreed. The claim is geometry plus memory, not memory instead of geometry.
8. **Spatial memory is more realistic than a scalar coordinate.**
   - Agreed. The final pass includes a lightweight spatial memory suite where zone-probe memory strongly beats aggregate geometry.
9. **The bibliography matrix is automated.**
   - Correct. It is a hostile sweep and boundary aid, not a substitute for final manual related-work polish.
