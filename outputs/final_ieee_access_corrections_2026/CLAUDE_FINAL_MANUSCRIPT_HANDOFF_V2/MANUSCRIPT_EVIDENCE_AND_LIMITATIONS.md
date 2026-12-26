# MANUSCRIPT METHODS, RESULTS, LIMITATIONS & PUBLICATION EVIDENCE

## Methods Evidence
- **Primary Resting-State Pipeline (*N* = 109):** 1–40 Hz zero-phase FIR bandpass, 50 & 60 Hz notch, common average reference, 128 Hz resample, FastICA (`n=15`, `0` ocular components removed because EEGMMIDB has 0 EOG channels), 2-s non-overlapping epochs with **`reject=None`** (no amplitude-based epoch rejection).
- **Sensitivity Pipeline (*N* = 107):** Absolute amplitude screening `|x| <= 300 µV` (`3e-4 V`), excluding `S022` and `S097` (0/30 R01 epochs retained).
- **wPLI Connectivity (`src/resting_state/connectivity.py`):** 4th-order Butterworth zero-phase `sosfiltfilt` (**8–13 Hz**), Hilbert analytic signal per epoch, imaginary cross-products pooled across all time samples of a run, averaged `0.5*(W_R01 + W_R02)`.
- **Target Definition:** Composite `0.5*(Task2 + Task4)` from 8–30 Hz FIR, +0.5 to +3.5 s, 4 CSP + Shrinkage LDA (`solver='lsqr', shrinkage='auto'`), 5-fold stratified CV (`N=80` split-half SB = `0.8876`; `N=109` inter-run `ICC(3,1)` = `0.6358` / `0.6821`).
- **Evaluation:** Subject-held-out 109-LOSO with fold-internal `StandardScaler` and inner CV/early stopping (`97/11` split, AdamW `lr=0.005`, patience `25`), framed as a **retrospective exploratory benchmark** conducted after the locked 80/29 sealed RF test (`r=0.2443`).

## Limitations & Caveats
1. No amplitude-based epoch rejection in primary pipeline; `abs_300uV` sensitivity shows tabular models are robust (`dR2` CIs span zero) while Primary GCN degrades (`dR2 = -0.1454 [-0.2959, -0.0101]`).
2. Post-80/29 retrospective model development (not a fully nested development pipeline).
3. No independent external validation cohort.
4. High seed sensitivity in Primary GCN (`R2 = +0.1019 ± 0.0694`).
5. Fixed-prediction permutations (Class A) do not re-run model fitting or HPO; model-refit permutations (Class B) do not re-run preprocessing/feature selection.
6. Regression-to-the-mean compression (Hybrid MAE worse than Mean Baseline in Q3: `6.46 vs 3.41 pp`).
