# FINAL IEEE ACCESS TECHNICAL AUDIT REPORT

**Date:** 2026-12-26  
**Audited Branch:** `audit/ieee-access-revalidation` (branched from `12b3dc3`)  
**Output Directory:** `outputs/final_ieee_audit_2026/`

---

## 1. Executive Audit Summary (All Critical Issues)

| Issue | Original Claim / Defect | Root Cause & Verification Evidence | Resolution & Status |
|---|---|---|---|
| **1. EEG Artifact Handling** | Manuscript claimed `±100 µV` rejection applied. | In `src/preprocessing/epochs.py`, `mne.Epochs` ran with `reject=None` (`100.0` µV never converted to `1e-4` V). Enforcing `±100 µV` PTP loses `97.66%` of epochs (`100/109` subjects have 0 epochs). | **CORRECTED & RE-RUN.** Re-ran full LOSO under `abs_300uV` (`\|x\| <= 300 µV`, `107/109` subjects retained in both R01 & R02): `Ridge PSD+wPLI` holds at `r=0.5738, R2=+0.3229`, while `Primary GCN (seed 42)` drops to `r=0.3158, R2=+0.0747`. |
| **2. wPLI Frequency Band & Estimator** | Conflicting descriptions (`8–12 Hz` vs `8–13 Hz`, per-epoch vs pooled). | Traced `src/resting_state/connectivity.py` + `configs/stage7_functional_connectivity.yaml`: 4th-order Butterworth zero-phase `sosfiltfilt` at **8–13 Hz**, Hilbert transform per epoch, pooled across all samples of a run, averaged `0.5*(W_R01 + W_R02)`. Verified `8–13 Hz` matches saved `.npy` to `0.000000e+00` (`8–12 Hz` differs by `0.3266`). | **VERIFIED.** `8–13 Hz` is the exact ground-truth band. |
| **3. 80/29 Sealed-Test Chronology** | Confirmatory framing risk in earlier drafts. | Commit `7f0c247` / `f1e04a0` (2026-09-14) locked `80` dev / `29` sealed RF (`643-D`): sealed `r = 0.2443` (`p = 0.2016`), `R2 = +0.0318`, `rerun_permitted: false`. Subsequent commits (`c8280fd`–`050d664`) reopened 109-subject LOSO exploration. | **VERIFIED & DOCUMENTED.** Must be framed strictly as retrospective exploratory benchmarking, not confirmatory validation. |
| **4. Run-Grouped Target Validation** | Original target used 5-fold trial-stratified CV; prior check didn't retrain models. | Built & executed full 109-subject LOSO retraining on 3-fold Leave-One-Run-Out target (`run_grouped_loso_retrained_predictions.csv`, `FINAL_RUN_GROUPED_TARGET.csv`). Target agreement `r=0.9228, rho=0.8890`. Retrained `Ridge PSD+wPLI` achieves `r=0.4664, R2=+0.2168`; `Primary GCN` achieves `r=0.4246, R2=+0.1723`. | **RE-RUN & VERIFIED.** Predictive signal persists under run-grouped target retraining. |
| **5. Split-Half Reliability Sample Size** | `0.8920` presented as `N=109`. | `N=80` dev cohort (`dev_target_reliability_alternatives_audit.csv`: `100-Split SB = 0.8876–0.8904`, `cross_task r = 0.5172`). `N=109` has `T2 ICC(3,1) = 0.6358`, `T4 ICC(3,1) = 0.6821`, `cross_task r = 0.5356`. | **CORRECTED.** Separate `N=80` vs `N=109` labels enforced in `FINAL_EXPERIMENT_MANIFEST.yaml` and Fig. 2. |
| **6. Ridge Discrepancy & Expanded Baselines** | `pred_ridge_spectral` (`R2=-0.0027`) was misattributed to nested-CV `alpha=1000`. | `pred_ridge_spectral` in `LOSO_OOF_predictions.csv` matched `StandardScaler + Ridge(alpha=100.0)` to `0.000000`. True nested-CV widened Ridge (`640-D`) achieves `r=0.4378, R2=+0.1899`. `PSD+wPLI Ridge (2656-D)` achieves `r=0.5906, R2=+0.3457, MAE=9.49 pp`; `wPLI Ridge (2016-D)` achieves `r=0.5230, R2=+0.2706`; `Sensorimotor Ridge (30-D)` achieves `r=0.4453, R2=+0.1906`. | **CORRECTED & REPRODUCED.** Versioned in `configs/expanded_baselines_v1.yaml`. |
| **7. GCN 5-Seed Selection** | Seed 42 (`R2=+0.2119`) headlined over 5-seed mean. | Verified from `ablation_oof_predictions.csv`: seeds `[42, 100, 2024, 777, 999]` give `R2 = +0.1019 ± 0.0694`, `r = 0.3542 ± 0.0671`, `MAE = 11.20 ± 0.51 pp`, `RMSE = 13.85 ± 0.54 pp`. | **VERIFIED & CORRECTED.** Lead with 5-seed mean; report seed 42 separately; do not claim GCN beats linear edge models. |
| **8. Statistical Rebuild (B=10,000)** | Older tables omitted expanded Ridge CIs & paired comparisons. | Recomputed all 12 models and 15 paired comparisons with `seed=0, B=10,000` (`FINAL_MODEL_METRICS.csv`, `FINAL_MODEL_BOOTSTRAP_CI.csv`, `FINAL_PAIRED_COMPARISONS.csv`). All pairwise differences among learned top models (`PSD+wPLI Ridge`, `wPLI Ridge`, `Hybrid`, `Primary GCN`, `Widened Ridge`, `RF`) span zero. | **RE-RUN & VERIFIED.** |
| **9. Figures & Reproducibility Suite** | Older PNGs had outdated numbers/text. | Regenerated all 9 figures programmatically (`outputs/final_ieee_audit_2026/figures/`). Created `tests/test_ieee_audit_reproducibility.py` (4/4 assertions pass) and `CITATION.cff`. | **CORRECTED & VERIFIED.** |

---

## 2. Model-Selection & Data-Leakage Audit Table

| Decision | Selected Configuration | Evidence (Source / Commit) | Was 109-LOSO Info Available? |
|---|---|---|---|
| **Feature selection** | 640-D relative PSD; 2,016-D wPLI; 2,656-D combined | `configs/stage6_spectral_features.yaml`, `configs/expanded_baselines_v1.yaml` | **Yes** (2,656-D & 640-D finalized post-80/29) |
| **Frequency bands** | 1–40 Hz (5 bands), wPLI 8–13 Hz | `configs/stage7_functional_connectivity.yaml` | **No** (pre-specified in Stage 6/7 configs) |
| **Graph topology** | Top-15% alpha wPLI + min degree-1 | `scripts/run_corrected_r04_r14_pipeline.py`, `c8280fd` | **Yes** (selected after 80/29 sealed test) |
| **GCN architecture** | 3-layer GCNConv (64 hidden, dropout 0.2) | `outputs/revision_2026_10/run_task4_ablation.py`, `c8280fd` | **Yes** (selected after 80/29 sealed test) |
| **Optimizer & early stop** | AdamW (`lr=0.005`), patience 25, 97/11 split | `outputs/revision_2026_10/run_task4_ablation.py` | **Yes** (tuned during post-sealed revision) |
| **Ridge / SVR grids** | Widened `alpha in [1e-3..1e5]`, `C in [1e-2..1e3]` | `outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv` | **Yes** (widened after observing `alpha=1000` edge) |
| **Ensemble weights** | Equal weight `0.5 * (GCN + RF)` | `LOSO_OOF_predictions.csv`, `050d664` | **Yes** (post-80/29) |
| **Seed selection** | Seed 42 vs 5-seed `[42,100,2024,777,999]` | `outputs/revision_2026_10/ablation_oof_predictions.csv` | **Yes** (seed 42 was best of 5 on 109-LOSO) |

---

## 3. Remaining Open Items Requiring Author Action Before Submission
1. **Zenodo DOI:** Mint a Zenodo archive of the final tagged GitHub release (`main`) and insert the DOI into Data & Code Availability.
2. **Author Information Confirmation:** Confirm exact publication name of 4th author (`Dr. Shri Devi S` vs `Shridevi S. Krishnakumar`), 4th affiliation (`Snap Inc.` vs `VIT Chennai`), and funding (`CNI` vs `NVIDIA Brev`).
3. **External Validation:** No independent external dataset was evaluated; must remain explicitly stated as a limitation.
