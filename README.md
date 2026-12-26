# Personalised EEG BCI Calibration via Resting-State Connectivity Prediction

**Authoritative Final Release Branch:** `audit/ieee-access-final-corrections` (tagged `ieee-access-final-audit-v1.0.1` / `v1.0.2`)  
**Frozen Results Commit SHA:** `2ffdbbec37898187228f274cfe7422e4c9d9f866`  
**Dataset:** PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB, *N* = 109 subjects, 64 channels)  
**Evaluation Protocol:** Subject-Held-Out Leave-One-Subject-Out (LOSO) Retrospective Exploratory Benchmark

---

## Quick Navigation for Reviewers

| Component | Location | Description |
|---|---|---|
| **Final Audit, Manifest & Authoritative CSVs** | [`outputs/final_ieee_access_corrections_2026/`](outputs/final_ieee_access_corrections_2026/) | Authoritative `FINAL_*.csv` tables (Mean Baseline `r/rho/p = NA`), matched *N* = 107 artifact sensitivity, quartile CIs, classified permutations, `FINAL_EXPERIMENT_MANIFEST.yaml`, `FINAL_IEEE_ACCESS_TECHNICAL_AUDIT_V3.md`, and `PERMITTED_AND_PROHIBITED_CLAIMS.md`. |
| **Frozen 109-Subject OOF Ledger** | [`LOSO_OOF_predictions.csv`](LOSO_OOF_predictions.csv) | Subject-level targets and out-of-fold predictions for Primary GCN, Hybrid Ensemble, GCN Ensemble, Refined ResGCN, RF, and legacy spectral baselines. |
| **Widened-Grid & Expanded Baselines** | [`outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv`](outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv)<br>[`outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv`](outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv) | Nested 5-fold CV widened-grid Ridge/SVR (640-D), vectorized wPLI Ridge (2,016-D), combined PSD+wPLI Ridge (2,656-D), and Sensorimotor C3/Cz/C4 Ridge (30-D). |
| **Artifact & Target Sensitivity Audits** | [`outputs/final_ieee_audit_2026/`](outputs/final_ieee_audit_2026/)<br>[`outputs/reviewer_verification_suite/`](outputs/reviewer_verification_suite/) | `abs_300uV` (`N=107`) sensitivity ledger, 3-fold Leave-One-Run-Out retrained ledger, and amplitude-threshold retention sensitivity across 218 recordings. |
| **Installation & Reproducibility Tests** | [`INSTALL_AND_REPRODUCIBILITY.md`](INSTALL_AND_REPRODUCIBILITY.md)<br>[`tests/test_ieee_audit_reproducibility.py`](tests/test_ieee_audit_reproducibility.py) | Pinned dependencies (`requirements.txt`) and 17 artifact-integrity/consistency tests. |
| **Final Publication Figures** | [`outputs/final_ieee_access_corrections_2026/figures/`](outputs/final_ieee_access_corrections_2026/figures/) | All 9 programmatically regenerated figures (`figure1`–`figure9`). |
| **Development, Sealed-Test & Historical Branches** | [`reports/`](reports/), `main`, `revision-ieee-access`, `archive/*` tags | Complete development-cohort benchmarks, locked 80/29 sealed-test evaluation (`reports/sealed_test_final_evaluation.csv`), and prior snapshots preserved intact. |
