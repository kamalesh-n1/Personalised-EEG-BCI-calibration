# PERMITTED VS. PROHIBITED MANUSCRIPT CLAIMS

## PERMITTED CLAIMS (Backed by Verified Evidence)
1. **Resting-state EEG predicts continuous MI-BCI decoding performance above chance** under strict 109-subject LOSO cross-validation (`PSD+wPLI Ridge 2,656-D`: `r = 0.5906 [0.4628, 0.6945]`, `R2 = +0.3457 [+0.1729, +0.4716]`, `MAE = 9.49 [8.26, 10.89] pp`; `wPLI Ridge 2,016-D`: `r = 0.5230`, `R2 = +0.2706`; `Hybrid Ensemble seed 42`: `r = 0.4716`, `R2 = +0.2221`; `Primary GCN seed 42`: `r = 0.4615`, `R2 = +0.2119`; `Primary GCN 5-seed mean`: `r = 0.3542 ± 0.0671`, `R2 = +0.1019 ± 0.0694`).
2. **All principal models (except Widened SVR) outperform the LOSO Mean Baseline** (`dR2` and `dMAE` 95% bootstrap CIs exclude zero).
3. **Graph structure acts primarily as a regularizer for the compact 10-D node representation** (node-only MLP collapses to `R2 = -0.2281`; shuffled adjacency degrades GCN to `R2 = +0.1617`), whereas **vectorized linear Ridge on wPLI (`R2 = +0.2706`) and PSD+wPLI (`R2 = +0.3457`) achieve higher point estimates** than both single-seed and 5-seed GCNs.
4. **Findings persist under run-grouped (3-fold Leave-One-Run-Out) target retraining** (`Ridge PSD+wPLI`: `r = 0.4664, R2 = +0.2168`; `Primary GCN`: `r = 0.4246, R2 = +0.1723`; target agreement `r = 0.9228`).
5. **Tabular linear/RF models remain stable under `|x| <= 300 µV` artifact-cleaned epochs (`N=107`)** (`Ridge PSD+wPLI`: `r = 0.5738, R2 = +0.3229`), whereas `Primary GCN (seed 42)` drops to `r = 0.3158, R2 = +0.0747`.
6. **Severe regression-to-the-mean shrinkage exists**: central quartiles Q2–Q3 show equal/lower MAE for the naive Mean Baseline (`6.62, 3.41 pp`), while learned models reduce extreme-quartile error (Q1, Q4).

## PROHIBITED CLAIMS (Contradicted by Evidence)
1. **DO NOT claim `±100 µV` epoch rejection was applied** in the primary pipeline (`mne.Epochs` ran with `reject=None`; enforcing `±100 µV` PTP loses `97.66%` of epochs and `100/109` subjects).
2. **DO NOT claim ocular/EOG ICA components were removed** (PhysioNet EEGMMIDB has 0 EOG channels; 0 ocular ICs removed).
3. **DO NOT claim Primary GCN or Hybrid significantly outperforms Widened Ridge, RF, or vectorized-wPLI/PSD+wPLI Ridge** (all pairwise 95% bootstrap CIs among these learned models span zero).
4. **DO NOT present seed 42 (`R2 = +0.2119`) as the sole representative GCN result** without prominently reporting the 5-seed mean (`R2 = +0.1019 ± 0.0694`).
5. **DO NOT describe the 109-LOSO benchmark as independent confirmatory validation** (the locked 80/29 sealed-test RF yielded `r = 0.2443, p = 0.2016`; subsequent 109-LOSO work is retrospective exploratory benchmarking).
6. **DO NOT claim split-half reliability `0.8920` (or `0.8876`) was computed on `N=109`** (it is `N=80` dev cohort; `N=109` has `ICC(3,1) = 0.6358 / 0.6821`).
7. **DO NOT claim `8–12 Hz` was used for wPLI** (`src/resting_state/connectivity.py` used `8–13 Hz`).
8. **DO NOT claim clinical readiness or individual calibration deployment.**
