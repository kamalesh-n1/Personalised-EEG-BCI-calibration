# PERMITTED, QUALIFIED, AND PROHIBITED MANUSCRIPT CLAIMS

## Provenance (Auto-Generated — Do Not Edit Manually)
- **Script:** `scripts/generate_permitted_claims.py` (v2.1.0)
- **Generated (UTC):** `2026-12-30T14:39:37.860573+00:00`
- **Source Commit:** `2ffdbbec37898187228f274cfe7422e4c9d9f866` (resolved via `manifest:FINAL_EXPERIMENT_MANIFEST.yaml`)
- **Authoritative Input CSVs & SHA256 Hashes:**
  - `FINAL_MODEL_METRICS.csv`: `bc61a9fd87ac656134c4c9e0120aee566b0dad481d8ad89900fd809da3050896`
  - `FINAL_MODEL_BOOTSTRAP_CI.csv`: `dff7c7455d85fbc57696a4ada52d53c60b221700479d38adcb32cef2731c0bd7`
  - `FINAL_PAIRED_COMPARISONS.csv`: `e5cd18d209683638d524e3d73fbe0685aaf600a5545bb07050538e53ee9c467b`
  - `FINAL_SEED_STABILITY.csv`: `6abdcd9ea91aeb71f211215ada22f0babd5e4e3c6f4e1d628843ad6e02e58260`
  - `FINAL_ARTIFACT_SENSITIVITY.csv`: `3f8ff9ac017f2f56ccd778d2dbaa97836a19c017bba7a0cab40e9d95c1fe6364`
  - `FINAL_MATCHED_ARTIFACT_SENSITIVITY.csv`: `9b73184586f6e76a2b573c621448a8e7db86eab4c718260935d032549085156f`
  - `FINAL_RUN_GROUPED_TARGET.csv`: `a39cf9adb0a12f65ce253d035028fea8c2f5579e708c744ced08899504a6135a`
  - `FINAL_QUARTILE_ANALYSIS.csv`: `b3e667f9bc067fa294b2aa7a359a0c382dff75aebd47ded9659f9e4ce22a81f0`
  - `FINAL_PERMUTATION_TESTS.csv`: `c3971008bf26d5cfce1e8dd99014579dd64d403cd632afb641bf8666ad55bfe4`

---

## 1. PERMITTED CLAIMS (Directly Supported by Authoritative CSVs)

1. **Resting-state EEG predicts continuous MI-BCI decoding performance above the LOSO Mean Baseline** (subject-held-out LOSO evaluation, primary pipeline without amplitude-based epoch rejection, *N* = 109):
   - **Ridge, PSD + wPLI (2,656-D):** r = 0.5906 [0.4683, 0.6945], R2 = +0.3457 [+0.1708, +0.4716], MAE = 9.49 [8.20, 10.86] pp, RMSE = 11.83 [10.45, 13.20] pp
   - **Ridge, Vectorized wPLI (2,016-D):** r = 0.5230 [0.3875, 0.6420], R2 = +0.2706 [+0.1022, +0.4001], MAE = 9.83 [8.44, 11.31] pp, RMSE = 12.49 [10.95, 14.04] pp
   - **Hybrid Ensemble (GCN + RF, seed 42):** r = 0.4716 [0.3174, 0.6014], R2 = +0.2221 [+0.0663, +0.3340], MAE = 10.49 [9.14, 11.93] pp, RMSE = 12.90 [11.43, 14.37] pp
   - **GCN Ensemble (seed 42):** r = 0.4701 [0.3037, 0.6090], R2 = +0.2187 [+0.0350, +0.3560], MAE = 10.40 [9.00, 11.89] pp, RMSE = 12.93 [11.28, 14.60] pp
   - **Primary GCN (seed 42):** r = 0.4615 [0.2924, 0.6017], R2 = +0.2119 [+0.0376, +0.3467], MAE = 10.44 [9.05, 11.93] pp, RMSE = 12.98 [11.30, 14.67] pp
   - **Refined ResGCN (seed 42):** r = 0.4579 [0.2944, 0.5982], R2 = +0.1981 [-0.0034, +0.3478], MAE = 10.49 [9.06, 12.00] pp, RMSE = 13.10 [11.43, 14.76] pp
   - **Ridge, Sensorimotor (30-D):** r = 0.4453 [0.3176, 0.5593], R2 = +0.1906 [+0.0329, +0.2999], MAE = 10.69 [9.32, 12.17] pp, RMSE = 13.16 [11.69, 14.66] pp
   - **Widened Ridge, Spectral (640-D):** r = 0.4378 [0.2901, 0.5629], R2 = +0.1899 [+0.0302, +0.3021], MAE = 10.75 [9.36, 12.19] pp, RMSE = 13.17 [11.65, 14.64] pp
   - **Random Forest, Spectral (640-D):** r = 0.4328 [0.2785, 0.5673], R2 = +0.1857 [+0.0172, +0.3028], MAE = 10.76 [9.37, 12.21] pp, RMSE = 13.20 [11.78, 14.58] pp
   - **Widened SVR (RBF), Spectral (640-D):** r = 0.3528 [0.1837, 0.5064], R2 = +0.1214 [-0.0451, +0.2311], MAE = 11.32 [9.91, 12.80] pp, RMSE = 13.71 [12.22, 15.19] pp
   - **Mean Baseline (LOSO):** r = NA, R2 = -0.0186 [-0.0668, -0.0186], MAE = 11.96 [10.40, 13.63] pp, RMSE = 14.76 [13.01, 16.47] pp
2. **Paired Comparisons Against Mean Baseline:** Models whose paired 95% bootstrap CI for $\Delta R^2$ excludes zero vs. Mean Baseline (6/7 tested): Ridge, PSD + wPLI (2,656-D), Ridge, Vectorized wPLI (2,016-D), Hybrid Ensemble (GCN + RF, seed 42), Primary GCN (seed 42), Widened Ridge, Spectral (640-D), Random Forest, Spectral (640-D).
3. **Paired Comparisons Among Learned Models:** Across 8 pairwise comparisons among learned models in `FINAL_PAIRED_COMPARISONS.csv`, `0` exclude zero on $\Delta R^2$ and `0` exclude zero on $\Delta\text{MAE}$. Therefore, no pairwise superiority claim among the top learned models is statistically supported.
4. **Observed-Performance Quartile Breakdown (Descriptive Subgroup Analysis):** Relative to the LOSO Mean Baseline, the Hybrid Ensemble exhibits **lower MAE in Q1, Q2, and Q4**, and **higher (worse) MAE in Q3**:
   - **Q1** (*n* = 27, mean 46.96%): Hybrid MAE = 13.73 [11.26, 16.21] pp (bias +13.70 pp) vs. Mean Baseline MAE = 17.06 [15.41, 18.85] pp (bias +17.06 pp)
   - **Q2** (*n* = 27, mean 57.30%): Hybrid MAE = 5.53 [3.96, 7.15] pp (bias +4.71 pp) vs. Mean Baseline MAE = 6.62 [5.69, 7.59] pp (bias +6.62 pp)
   - **Q3** (*n* = 27, mean 66.33%): Hybrid MAE = 6.46 [4.97, 8.02] pp (bias -1.87 pp) vs. Mean Baseline MAE = 3.41 [2.46, 4.42] pp (bias -2.49 pp)
   - **Q4** (*n* = 28, mean 84.12%): Hybrid MAE = 16.06 [13.10, 19.01] pp (bias -15.72 pp) vs. Mean Baseline MAE = 20.44 [17.57, 23.45] pp (bias -20.44 pp)

---

## 2. QUALIFIED CLAIMS (Supported Only With Mandatory Caveats)

1. **Primary GCN Seed Variability:** Across 5 random seeds (42, 100, 2024, 777, 999), Primary GCN achieves mean $r = 0.3542 +/- 0.0671$, $R^2 = +0.1019 +/- 0.0694$, $\text{MAE} = 11.20 +/- 0.51$ pp, $\text{RMSE} = 13.85 +/- 0.54$ pp; seed 42 alone achieved $r = 0.4615$, $R^2 = +0.2119$, $\text{MAE} = 10.44$ pp.
2. **Matched-Subject Artifact-Screening Sensitivity (*N* = 107):** Under `abs_300uV` screening (`|x| <= 300 uV`, 2 subjects excluded), paired differences (`Screened - Original Matched`, *B* = 10,000, seed 0):
   - **Ridge PSD+wPLI (2,656-D):** Orig (*N*=107) $R^2=+0.3491$ vs. Screened (*N*=107) $R^2=+0.3229$; $\Delta R^2 = -0.0261$ [-0.0931, +0.0444], $\Delta \text{MAE} = +0.27$ [-0.35, +0.89] pp.
   - **Ridge wPLI (2,016-D):** Orig (*N*=107) $R^2=+0.2728$ vs. Screened (*N*=107) $R^2=+0.2295$; $\Delta R^2 = -0.0433$ [-0.1373, +0.0525], $\Delta \text{MAE} = +0.31$ [-0.42, +1.08] pp.
   - **Widened Ridge (640-D):** Orig (*N*=107) $R^2=+0.1955$ vs. Screened (*N*=107) $R^2=+0.2112$; $\Delta R^2 = +0.0157$ [-0.0331, +0.0636], $\Delta \text{MAE} = -0.24$ [-0.63, +0.14] pp.
   - **Random Forest (640-D):** Orig (*N*=107) $R^2=+0.1879$ vs. Screened (*N*=107) $R^2=+0.1967$; $\Delta R^2 = +0.0089$ [-0.0630, +0.0847], $\Delta \text{MAE} = -0.11$ [-0.62, +0.40] pp.
   - **Primary GCN (seed 42):** Orig (*N*=107) $R^2=+0.2200$ vs. Screened (*N*=107) $R^2=+0.0747$; $\Delta R^2 = -0.1454$ [-0.2959, -0.0101], $\Delta \text{MAE} = +1.14$ [+0.13, +2.15] pp.
   - **Hybrid Ensemble (seed 42):** Orig (*N*=107) $R^2=+0.2270$ vs. Screened (*N*=107) $R^2=+0.1712$; $\Delta R^2 = -0.0558$ [-0.1349, +0.0224], $\Delta \text{MAE} = +0.37$ [-0.20, +0.94] pp.
3. **Run-Grouped Target Sensitivity (*N* = 109):** Retraining models from scratch on the 3-fold Leave-One-Run-Out target yields:
   - **Ridge PSD+wPLI (2,656-D):** $r = 0.4664$, $R^2 = +0.2168$, $\text{MAE} = 9.26$ pp
   - **Ridge wPLI (2,016-D):** $r = 0.4435$, $R^2 = +0.1943$, $\text{MAE} = 9.23$ pp
   - **Primary GCN (seed 42):** $r = 0.4246$, $R^2 = +0.1723$, $\text{MAE} = 9.82$ pp
4. **Permutation Tests (Distinguish Class A Fixed-Prediction vs. Class B Model-Refit):**
   - `hybrid` (A_Fixed_Prediction): *B* = 1000, obs $R^2 = +0.2221$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `gcn` (A_Fixed_Prediction): *B* = 1000, obs $R^2 = +0.2119$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `rf` (A_Fixed_Prediction): *B* = 1000, obs $R^2 = +0.1857$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `ridge` (A_Fixed_Prediction): *B* = 1000, obs $R^2 = -0.0027$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `ridge` (B_Model_Refit): *B* = 1000, obs $R^2 = -0.0027$, exceedances *b* = 58, corrected $p = 0.0589$.
   - `rf` (B_Model_Refit): *B* = 200, obs $R^2 = +0.1857$, exceedances *b* = 0, corrected $p = 0.0050$.
   - `Ridge_PSD_wPLI_2656D` (B_Model_Refit): *B* = 1000, obs $R^2 = +0.3457$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `Ridge_wPLI_2016D` (B_Model_Refit): *B* = 1000, obs $R^2 = +0.2706$, exceedances *b* = 0, corrected $p = 0.0010$.
   - `Widened_Ridge_640D` (B_Model_Refit): *B* = 1000, obs $R^2 = +0.1899$, exceedances *b* = 0, corrected $p = 0.0010$.

---

## 3. PROHIBITED CLAIMS (Must NOT Appear in Manuscript)

1. **NO GCN superiority over PSD+wPLI Ridge or wPLI Ridge** (tabular linear Ridge models achieve higher point estimates, and paired CIs span zero).
2. **NO claim of independent external validation** (only PhysioNet EEGMMIDB *N* = 109 was evaluated).
3. **NO claim of clinical readiness or clinical decision-support utility.**
4. **NO claim of confirmatory validation from the 109-subject LOSO benchmark** (the locked 80/29 sealed-test RF evaluation yielded $r = 0.2443$; 109-LOSO is a retrospective exploratory benchmark).
5. **NO claim that the primary pipeline was artifact-cleaned** (`reject=None` was active in the primary pipeline; `abs_300uV` is a separate sensitivity analysis).
6. **NO claim that ICA removed ocular artifacts** (0 EOG channels exist and 0 ocular components were removed).
7. **NO claim of generalization beyond EEGMMIDB without external evidence.**
8. **NO claim of a fully nested research/model-development pipeline** (architecture, graph topology, and grid choices were informed by full-cohort LOSO results).
9. **NO causal claims** (observational cross-subject associations only).
10. **NO reporting of Mean Baseline Pearson *r* or Spearman $\rho$ as meaningful negative correlation** (marked `NA`).
11. **NO claim that Mean Baseline outperforms Hybrid in Q2** (Hybrid outperforms Mean Baseline in Q1, Q2, and Q4; Mean Baseline is lower only in Q3).
