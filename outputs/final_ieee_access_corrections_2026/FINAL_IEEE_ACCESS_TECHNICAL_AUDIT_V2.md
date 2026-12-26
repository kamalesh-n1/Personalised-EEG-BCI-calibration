# FINAL IEEE ACCESS TECHNICAL AUDIT (V2 — POST-CORRECTION ROUND)

**Date:** 2026-12-26  
**Branch:** `audit/ieee-access-final-corrections`  
**Release Tag:** `ieee-access-final-audit-v1.0.0`  
**Output Directory:** `outputs/final_ieee_access_corrections_2026/`

---

## 1. Preprocessing & Artifact-Handling Distinction (Issue 1)

| Pipeline | Amplitude Rejection | Subjects | Purpose |
|---|---|---:|---|
| **Primary** | None (`reject=None` in `src/preprocessing/epochs.py`) | 109 | Original benchmark (CAR, 1–40 Hz FIR, 50/60 Hz notch, FastICA `n=15` with 0 ocular ICs removed) |
| **Sensitivity** | Absolute amplitude `<= 300 µV` (`3e-4 V`) | 107 | Robustness analysis (`S022` and `S097` excluded due to 0/30 R01 epochs retained) |

- **Terminology Corrected:** Removed all phrasing implying the primary pipeline was artifact-cleaned or that ICA removed ocular artifacts (EEGMMIDB has 0 EOG channels; 0 ocular ICs were removed).

---

## 2. Matched-Subject Artifact Sensitivity (`N = 107`, Issue 2)

Comparing `Screened (abs_300uV, N=107)` against `Original Matched (N=107)` (`B=10,000`, `seed=0`, `delta = Screened - Original Matched`):
- **Excluded subjects:** `S022` (R01 `0/30`, R02 `30/30`, actual MI `71.93%`) and `S097` (R01 `0/30`, R02 `28/29`, actual MI `63.34%`). Targets on the 107 matched subjects are identical (`max diff = 0.00e+00`).
- **Ridge PSD+wPLI (2,656-D):** Orig `R2=+0.3491` vs Scr `R2=+0.3229`, `dR2=-0.0261 [-0.0931, +0.0444]`, `dMAE=+0.27 [-0.35, +0.89] pp` (CI spans zero).
- **Ridge wPLI (2,016-D):** Orig `R2=+0.2728` vs Scr `R2=+0.2295`, `dR2=-0.0433 [-0.1373, +0.0525]`, `dMAE=+0.31 [-0.42, +1.08] pp` (CI spans zero).
- **Widened Ridge (640-D):** Orig `R2=+0.1955` vs Scr `R2=+0.2112`, `dR2=+0.0157 [-0.0331, +0.0636]`, `dMAE=-0.24 [-0.63, +0.14] pp` (CI spans zero).
- **Random Forest (640-D):** Orig `R2=+0.1879` vs Scr `R2=+0.1967`, `dR2=+0.0089 [-0.0630, +0.0847]`, `dMAE=-0.11 [-0.62, +0.40] pp` (CI spans zero).
- **Primary GCN (seed 42):** Orig `R2=+0.2200` vs Scr `R2=+0.0747`, `dR2=-0.1454 [-0.2959, -0.0101]`, `dMAE=+1.14 [+0.13, +2.15] pp` (significant degradation).
- **Hybrid Ensemble (seed 42):** Orig `R2=+0.2270` vs Scr `R2=+0.1712`, `dR2=-0.0558 [-0.1349, +0.0224]`, `dMAE=+0.37 [-0.20, +0.94] pp` (CI spans zero).

---

## 3. Mean Baseline Correlation Fix (Issue 3)
- Removed mechanically induced `-1.0` Pearson `r` / Spearman `rho` and `0.0` `p`-value from `FINAL_MODEL_METRICS.csv`, `FINAL_MODEL_BOOTSTRAP_CI.csv`, `FINAL_RUN_GROUPED_TARGET.csv`, and Figure 5 (`r = NA`, `rho = NA`, `p = NA`), while retaining `R2`, `MAE`, and `RMSE`.

---

## 4. Quartile Analysis Correction (Issue 4)
- Verified directly from frozen ledgers: Hybrid Ensemble achieves **lower MAE than Mean Baseline in Q1 (`13.73 vs 17.06 pp`), Q2 (`5.53 vs 6.62 pp`), and Q4 (`16.06 vs 20.44 pp`)**, and **worse MAE in Q3 (`6.46 vs 3.41 pp`)**.

---

## 5. Permutation Classification & Figure 3 Terminology (Issues 6 & 7)
- Classified all permutation tests in `FINAL_PERMUTATION_TESTS.csv` into **Class A (Fixed-Prediction, no refit)** vs **Class B (Model-Refit, HPO repeated, preprocessing/feature selection not repeated)** with $p=(b+1)/(B+1)$. Full-pipeline permutations (Class C) were not performed.
- Renamed Figure 3 to **"109-Subject LOSO Evaluation Protocol for Retrospective Exploratory Benchmarking"**, explicitly separating fold-internal scaling/HPO from full-cohort retrospective development decisions.

---

## 6. Unresolved Items Requiring Author Action
1. **Zenodo DOI:** **UNRESOLVED** — Repository owner must archive the tagged GitHub release (`ieee-access-final-audit-v1.0.0`) on Zenodo and insert the verified DOI.
2. **Author & Funding Confirmation:** **UNRESOLVED** — See `AUTHOR_CONFIRMATION_REQUIRED.md`.
