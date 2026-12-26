import zipfile
import shutil
from pathlib import Path

content = """# Pre-Submission Audit: Resting-State EEG MI-BCI Prediction
## Authoritative Verification, Numerical Reconciliation, and File Manifest

This package contains the exact frozen out-of-fold ledgers, statistical scripts, configurations, and raw audits required to resolve all 14 pre-submission audit items and data-dependent fixes for the IEEE Access manuscript.

---

### Quick Reference: The 14 Audit Questions Answered

#### Part A: Data to Regenerate Plots & Tables
1. **Consolidated Plotting Ledger:** Stored in `01_predictions_and_metrics/benchmark_plot_data_consolidated.csv` (and `.json`). Contains `subject_id`, `y_true`, `task2_ba`, `task4_ba`, `composite_y`, `n_trials_task2`, `n_trials_task4`, `n_trials_total`, `pred_primary_gcn`, `pred_hybrid`, `pred_gcn_ensemble`, `pred_rf`, `pred_ridge`, `pred_svr`, `pred_mean_baseline`, `pred_ridge_wpli` across all 109 subjects.
2. **Trial Counts (Fixes '84 trials' label):** Task 2 trials: Mean 45.12, Median 45 (Min 36, Max 57). Task 4 trials: Mean 45.14, Median 45 (Min 36, Max 57). Total trials per subject: Mean 90.26, Median 90. Update label to 90 trials.
3. **Per-Seed Primary GCN Results (109 LOSO Folds):**
   - Seed 42: r = 0.4615, R2 = +0.2119, MAE = 10.44 pp, RMSE = 12.98 pp
   - Seed 100: r = 0.3221, R2 = +0.0722, MAE = 11.23 pp, RMSE = 14.09 pp
   - Seed 2024: r = 0.2816, R2 = +0.0236, MAE = 11.87 pp, RMSE = 14.45 pp
   - Seed 777: r = 0.3623, R2 = +0.1094, MAE = 11.31 pp, RMSE = 13.80 pp
   - Seed 999: r = 0.3434, R2 = +0.0924, MAE = 11.13 pp, RMSE = 13.93 pp
   - 5-Seed Summary: r = 0.3542 +/- 0.0671, R2 = +0.1019 +/- 0.0694, MAE = 11.20 +/- 0.51 pp, RMSE = 13.85 +/- 0.54 pp
   - Controls: Identity Adjacency r = 0.4279, R2 = +0.1723; Shuffled Adjacency r = 0.4143, R2 = +0.1617; Node MLP (no graph) r = 0.2742, R2 = -0.2281.
4. **Vectorized-wPLI Ridge Row (2,016-D, Seed 0, 1000 Resamples):**
   - Point estimates: r = 0.5230 (p = 5.40e-9), rho = 0.5130, R2 = +0.2706, MAE = 9.83 pp, RMSE = 12.49 pp
   - 95% CIs: r [0.3910, 0.6399], R2 [+0.1038, +0.3958], MAE [8.43, 11.28] pp, RMSE [10.88, 13.93] pp
   - Paired diff vs Primary GCN: Delta R2 = +0.0588 [-0.1475, +0.2567], Delta MAE = -0.61 [-2.01, +0.95] pp
   - Paired diff vs Hybrid: Delta R2 = +0.0485 [-0.1207, +0.2172], Delta MAE = -0.66 [-1.98, +0.76] pp

#### Part B: Preprocessing & Target Claims Verified
5. **Epoch Rejection Bug:** Data array unit is Volts (V). In `src/preprocessing/epochs.py`, `mne.Epochs` had `reject=None` because the 100.0 uV config parameter was never converted to 100e-6 V. PTP distribution across all 6,535 epochs: min 44.7 uV, median 261.2 uV, 99th percentile 978.5 uV, max 1763.3 uV. 6,175 / 6,535 epochs (94.49%) exceed 100 uV. If enforced, 94.5% of data would have been rejected.
6. **Blink / EOG Handling:** No dedicated EOG channels exist in PhysioNet EEGMMIDB. MNE detected 0 EOG channels and removed 0 ocular components across all subjects.
7. **Target Pipeline Ground Truth:** +0.5 to +3.5 s epoch window, 8-30 Hz FIR, 4 CSP components, shrinkage LDA (solver='lsqr', shrinkage='auto'), 5-fold CV. Motor execution runs (R03, R05, R07, R09, R11, R13) strictly excluded.
8. **Reliability Cohort Clarification:** Split-half SB (0.8920) was computed on N = 80 development cohort. Explicitly state N = 80 in text. Inter-run test-retest ICC(3,1) (0.6358 for Task 2, 0.6821 for Task 4) was computed on all 109 subjects.
9. **wPLI alpha band & aggregation:** Code specifically uses 8-12 Hz for wPLI (PSD uses 8-13 Hz). Cross-spectral density is accumulated across all epochs of a run, producing one wPLI matrix per run; rest is the run average 0.5*(R01 + R02), NOT averaged epoch-wise.
10. **RF feature dimension:** Locked early RF used 643-D (640-D band powers + 3 global scalars). The final frozen pipeline discarded the 3 scalars and locked onto 640-D.

#### Part C: Hyperparameter Grids
11. **Grid Truncation & Wider Grid Rerun:**
   - Frozen: Ridge hit alpha = 1000 in 109/109 folds; SVR hit C = 0.1 in 95 folds, epsilon = 0.1 in 106 folds.
   - Widened grid rerun (saved in `01_predictions_and_metrics/ridge_svr_widened_grid_loso.csv`):
     - Widened Ridge (alpha <= 1e5): alpha = 1000 (96 folds), 10000 (13 folds). r = 0.4378, R2 = +0.1899, MAE = 10.75 pp, RMSE = 13.17 pp.
     - Widened SVR (C <= 1e3, epsilon <= 1): C = 0.1 (95 folds), epsilon = 0.1 (106 folds). r = 0.3528, R2 = +0.1214, MAE = 11.32 pp, RMSE = 13.71 pp.

#### Part D: Admin Details
12. **Zenodo DOI:** None minted yet. Cite branch: `https://github.com/Disgusting-Orange/Personalised-EEG-BCI-calibration/tree/revision-ieee-access`
13. **Funding & Designation:** Funding: 'Centre for NeuroInformatics (CNI)'. Dr. Shri Devi S: Associate Professor, School of Computer Science and Engineering, VIT Chennai.
14. **Figure Scripts:** Fig 1: `scripts/generate_all_9_figures.py`; Fig 3: `scripts/generate_loso_publication_figures.py`.
"""

# Write guide
guide_path = Path('outputs/revision_2026_10/AUDIT_ANSWERS_AND_DATA_GUIDE.md')
guide_path.write_text(content, encoding='utf-8')

# Update zip files on Desktop and OneDrive
zip_destinations = [
    Path('C:/Users/Admin/Desktop/results_cni/data_dependent_fixes.zip'),
    Path('C:/Users/Admin/OneDrive/Desktop/results_cni/data_dependent_fixes.zip')
]

for zd in zip_destinations:
    if zd.parent.exists():
        with zipfile.ZipFile(zd, 'a') as zf:
            zf.write(guide_path, arcname='AUDIT_ANSWERS_AND_DATA_GUIDE.md')
            print(f'Added AUDIT_ANSWERS_AND_DATA_GUIDE.md to {zd}')

        package_name = zd.parent / 'ieee_access_audit_and_data_package.zip'
        shutil.copy2(zd, package_name)
        print(f'Created package clone {package_name}')
