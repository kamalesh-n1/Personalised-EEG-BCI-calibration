# Personalised EEG BCI Calibration via Resting-State Connectivity Prediction

**Initial Analysis Branch:** `main` (synchronized 1:1 with `revision-ieee-access`)  
**Revision Reruns Branch:** `audit/ieee-access-reruns-2026` (commit `7e75b7f`)  
**Dataset:** PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB, *N* = 109 subjects, 64 channels)  
**Evaluation Protocol:** Strict Subject-Independent Leave-One-Subject-Out (LOSO) Cross-Validation

> **Note:** Results in the IEEE Access manuscript that come from the revision reruns are on branch `audit/ieee-access-reruns-2026` (commit `7e75b7f`). `main` holds the initial analysis.

---

## Quick Navigation for Reviewers

| Component | Location | Description |
|---|---|---|
| **Frozen 109-Subject OOF Ledger** | [`LOSO_OOF_predictions.csv`](LOSO_OOF_predictions.csv) | Subject-level targets and out-of-fold predictions for Primary GCN, Hybrid Ensemble, GCN Ensemble, Refined ResGCN, RF, and legacy spectral baselines. |
| **Widened-Grid & Expanded Baselines** | [`outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv`](outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv)<br>[`outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv`](outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv) | Nested 5-fold CV widened-grid Ridge/SVR (640-D), vectorized wPLI Ridge (2,016-D), combined PSD+wPLI Ridge (2,656-D), and Sensorimotor C3/Cz/C4 Ridge (30-D). |
| **Statistical Tables, CIs, Ablations & Permutations** | [`outputs/revision_2026_10/`](outputs/revision_2026_10/) | Verified point estimates (`table4_verified_point_estimates.csv`), 1,000-resample bootstrap CIs (`table_ci_bootstrap_1000.csv`), paired differences (`table_paired_differences.csv`), 5-seed & topology ablations (`table_ablation_results.csv`), quartile/error-band diagnostics, and target-permutation tests (`permutation_test_summary.json`). |
| **Artifact & Target Sensitivity Audits** | [`outputs/reviewer_verification_suite/`](outputs/reviewer_verification_suite/)<br>[`artifact_rejection_audit_resting_218_recordings.csv`](artifact_rejection_audit_resting_218_recordings.csv) | Amplitude-threshold retention sensitivity across all 218 resting recordings (`artifact_retention_sensitivity.csv`) and 3-fold Leave-One-Run-Out vs. 5-fold trial-stratified target sensitivity (`run_grouped_target_sensitivity.csv`). |
| **Configurations & Reproduction Scripts** | [`configs/`](configs/), [`src/`](src/), [`scripts/`](scripts/), [`compute_revision_stats.py`](compute_revision_stats.py) | Complete YAML configurations, preprocessing/decoding/graph modules, and statistical/plotting scripts. |
| **Publication Figures** | [`figures/final_suite/`](figures/final_suite/) | All 9 publication figures generated from the frozen ledgers. |
| **Development, Sealed-Test & Negative Results** | [`reports/`](reports/), [`audit/`](audit/) | Full development-cohort benchmarks, one-shot sealed-test evaluation (`sealed_test_final_evaluation.csv`), MC-dropout uncertainty checks, commonality variance partitioning, and documented limitations (`known_limitations_and_challenges.md`). |

---

## Reproducibility & Branch Policy

- **`main`** holds the initial analysis code, configurations, frozen ledgers, sensitivity checks, and historical/negative experiment records. Results in the IEEE Access manuscript that come from the revision reruns are on branch **`audit/ieee-access-reruns-2026`** (commit `7e75b7f`).
- Earlier development branches are preserved as read-only Git tags (`archive/v1-june-prototype`, `archive/v1-preprocessing-roadmap`, `archive/v2-gcn-calibration`) so no prior experiment or prototype is lost.
- Note on legacy vs. widened-grid Ridge: `pred_ridge_spectral` in `LOSO_OOF_predictions.csv` ($R^2 = -0.0027$) reflects an earlier fixed-$\alpha=100.0$ run, whereas nested 5-fold CV on the widened grid (`ridge_svr_widened_grid_loso.csv`, $\alpha \in [10^{-3}, 10^5]$) selects $\alpha \in \{1000, 10000\}$ ($R^2 = +0.1899$). Both are preserved for full transparency.
