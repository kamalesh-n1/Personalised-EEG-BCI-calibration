# Personalised EEG BCI Calibration via Resting-State Connectivity Prediction

**Revision Reruns Branch:** `audit/ieee-access-reruns-2026`  
**Initial Analysis Branch:** `main` (commit `12b3dc3`, README updated at `637da4b`)  
**Dataset:** PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB v1.0.0, *N* = 109 subjects, 64 channels, [doi:10.13026/C28G6P](https://doi.org/10.13026/C28G6P))  
**Evaluation Protocol:** Subject-Held-Out Leave-One-Subject-Out (LOSO) Retrospective Exploratory Benchmark  
**License:** Code under [MIT License](LICENSE); derived features/targets under PhysioNet ODC-By-1.0 attribution.

> **Note:** Results in the IEEE Access manuscript that come from the revision reruns are on branch `audit/ieee-access-reruns-2026`. `main` holds the initial analysis.

---

## Quick Navigation for Reviewers

| Component | Location | Description |
|---|---|---|
| **Revision Rerun Scripts** | [`common.py`](common.py), [`rerun_*.py`](rerun_compute_all_stats_and_figures.py), [`class_a_permutations.py`](class_a_permutations.py) | Standalone scripts that retrain all tabular, 5-seed GCN, graph ablation, and Class B refit-permutation models, recompute ICC(3,1) from raw EDFs, and regenerate all stats & figures. |
| **Revision Rerun Ledgers & Tables** | `rerun_*.csv`, `resting_sfreq_check.csv`, [`rerun_figures/`](rerun_figures/) | Full 109-subject (and 107-subject screened) OOF prediction ledgers, 10,000-resample CIs, paired differences, quartile/calibration tables, and regenerated figures. |
| **Derived Features, Connectivity & Targets** | `outputs/features/`, `outputs/connectivity/`, `outputs/features_screened/`, `outputs/connectivity_screened/`, `outputs/targets/`, [`outputs/benchmark/loso_splits.json`](outputs/benchmark/loso_splits.json) | 640-D relative band powers, 64×64 alpha-band wPLI matrices, ±300 µV screened features, MI targets, and LOSO fold manifest (allows full model retraining without downloading 2.6 GB of raw EDFs). |
| **Initial Analysis & Historical Ledgers** | [`LOSO_OOF_predictions.csv`](LOSO_OOF_predictions.csv), [`outputs/revision_2026_10/`](outputs/revision_2026_10/), [`outputs/final_ieee_access_corrections_2026/`](outputs/final_ieee_access_corrections_2026/) | Frozen initial-analysis ledgers (including SVR, ResGCN, GCN ensemble, sensorimotor ridge, and 80/29 sealed-test records in `reports/`). |
| **Installation & Full Reproduction** | [`INSTALL_AND_REPRODUCIBILITY.md`](INSTALL_AND_REPRODUCIBILITY.md), [`requirements.txt`](requirements.txt) | Pinned Python 3.11 environment, test suite (`tests/`), and step-by-step commands to reconstruct from raw EEG or retrain directly from derived features. |

---

## Rerun Scripts Overview (`audit/ieee-access-reruns-2026`)

| Script | Inputs | Outputs | Purpose |
|---|---|---|---|
| `rerun_tabular.py` | `outputs/features/`, `outputs/connectivity/`, `*_screened/` | `rerun_tabular_{primary,rungroup,screened}.csv` | Nested 5-fold CV Ridge (10^-3..10^5) for PSD, wPLI, PSD+wPLI, and RF (100 trees, `sqrt`, `seed=42+fold`) + RF Class B permutations. |
| `rerun_gcn.py` | `outputs/features/`, `outputs/connectivity/`, `*_screened/` | `rerun_gcn_{primary,rungroup,screened}.csv` | 3-layer GCN across all 5 seeds (`42, 100, 2024, 777, 999`) for primary, run-grouped, and ±300 µV screened cohorts. |
| `rerun_graph_ablations.py` | `outputs/features/`, `outputs/connectivity/` | `rerun_graph_ablations.csv` | Seed-42 GCN ablations (self-loops only and node-permuted adjacency). |
| `rerun_refit_permutations_exact.py` | `outputs/features/`, `outputs/connectivity/` | `rerun_refit_permutations_1000.csv` | Exact 5-fold CV dual-form Ridge Class B refit permutation tests (`B = 1000`). |
| `class_a_permutations.py` | `rerun_gcn_primary.csv`, `rerun_tabular_primary.csv` | `rerun_class_a_permutations.csv` | Fixed-prediction Class A target permutations (`B = 1000`, seed 142). |
| `rerun_compute_all_stats_and_figures.py` | `rerun_*.csv`, `LOSO_OOF_predictions.csv` | `rerun_*_summary.csv`, `rerun_model_bootstrap_ci.csv`, `rerun_paired_comparisons.csv`, `rerun_figures/` | Computes 10,000-resample subject bootstrap CIs, paired differences, matched *N* = 107 comparison, quartiles, calibration, and Figures 1 & 4–9. |
| `rerun_icc_from_raw.py` | `data/raw/eegmmidb/` (raw EDFs) | `rerun_icc_reliability.csv` | Recomputes Task 2 & Task 4 inter-run `ICC(3,1)` and cross-task *r* directly from raw EEGMMIDB EDFs. |
| `check_resting_sfreq.py` | `outputs/preprocessed/epochs/` (`.fif`) | `resting_sfreq_check.csv` | Verifies sampling rate (160 Hz) and reference across all 218 resting-state epoch files. |
| `make_screened_features.py` | `outputs/preprocessed/epochs/` (`.fif`) | `outputs/features_screened/`, `outputs/connectivity_screened/` | Applies ±300 µV absolute-amplitude epoch screening and recomputes spectral/wPLI features. |

---

## Reconstructing Everything From Scratch (Raw EEG → Final Results)

See [`INSTALL_AND_REPRODUCIBILITY.md`](INSTALL_AND_REPRODUCIBILITY.md) for the exact step-by-step commands for:
1. **End-to-end reconstruction from raw EEGMMIDB EDFs:** `scripts/run_checkpoint.py` (Stages 2–5 preprocessing & MI targets across all 109 subjects) → `scripts/run_stage6_spectral.py` → `scripts/run_stage7_connectivity.py` → `make_screened_features.py` → `rerun_*.py`.
2. **Model retraining & statistical reproduction without raw EDFs:** directly from the derived features/targets included in this branch.

---

## Dataset Attribution

The derived features, connectivity matrices, and target files in `outputs/` are derived from the PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB v1.0.0, [doi:10.13026/C28G6P](https://doi.org/10.13026/C28G6P)), licensed under **ODC-By-1.0**:
- Schalk, G., McFarland, D. J., Hinterberger, T., Birbaumer, N., & Wolpaw, J. R. (2004). *BCI2000: a general-purpose brain-computer interface (BCI) system*. IEEE Trans. Biomed. Eng., 51(6), 1034–1043.
- Goldberger, A. L., et al. (2000). *PhysioBank, PhysioToolkit, and PhysioNet*. Circulation, 101(23), e215–e220.
