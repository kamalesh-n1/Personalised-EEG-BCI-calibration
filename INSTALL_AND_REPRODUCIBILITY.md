# Installation & Reproducibility Guide

## 1. Platform-Specific Installation

### Step 1: Create a Python 3.11 virtual environment
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate
```

### Step 2: Install PyTorch & PyTorch Geometric (Platform-Specific)
Install the PyTorch wheel matching your hardware (CPU-only or CUDA) **before** `requirements.txt`:

- **CPU-only (Windows / Linux):**
  ```bash
  pip install torch==2.13.0 --index-url https://download.pytorch.org/whl/cpu
  pip install torch-geometric==2.8.0
  ```
  *(Windows note: import `torch` before `numpy`/`scipy`/`xgboost` in scripts, as `c10.dll` must initialize before NumPy/SciPy OpenMP libraries on Windows.)*
- **CUDA 12.x (Linux / Windows GPU):**
  Follow the official selector at https://pytorch.org/get-started/locally/ for `torch==2.13.0`, then install `torch-geometric==2.8.0`.
- **macOS (Apple Silicon / CPU):**
  ```bash
  pip install torch==2.13.0 torch-geometric==2.8.0
  ```

### Step 3: Install remaining pinned dependencies
```bash
pip install -r requirements.txt
```

---

## 2. Reproducibility Verification

### A. Run the Automated Test Suite
```bash
pytest tests/ -q
```
- `tests/test_ieee_audit_reproducibility.py` (17 tests) verifies frozen ledgers, feature dimensions (`640-D`, `2,016-D`, `2,656-D`), LOSO fold disjointness, training-only `StandardScaler` placement, bootstrap CIs, paired comparisons, permutation `p=(b+1)/(B+1)`, Mean Baseline `NA` correlations, and claims provenance.
- `tests/test_stage*.py` (40 tests) verify preprocessing, spectral, connectivity, baseline, graph, and statistical modules (tests that require raw-derived `.fif` epochs skip cleanly when `outputs/preprocessed/epochs/` is not present).

### B. Retrain All Revision Models & Regenerate Stats/Figures (No Raw EDFs Needed)
Because the derived 640-D spectral features, 64×64 alpha-band wPLI matrices, ±300 µV screened features, MI targets, and `outputs/benchmark/loso_splits.json` are included in this branch, you can retrain every model from scratch directly:
```bash
python rerun_tabular.py --analysis primary --permutations
python rerun_tabular.py --analysis rungroup
python rerun_tabular.py --analysis screened
python rerun_gcn.py --analysis primary
python rerun_gcn.py --analysis rungroup
python rerun_gcn.py --analysis screened
python rerun_graph_ablations.py
python rerun_refit_permutations_exact.py
python class_a_permutations.py
python rerun_compute_all_stats_and_figures.py
```

### C. Full End-to-End Reconstruction From Raw PhysioNet EDFs
Raw PhysioNet EEGMMIDB EDF files (`data/raw/eegmmidb/`, ~2.6 GB) are not redistributed in Git. To reconstruct every intermediate artifact from raw EEG:
1. Download EEGMMIDB v1.0.0 (`https://physionet.org/content/eegmmidb/1.0.0/`, DOI `10.13026/C28G6P`) into `data/raw/eegmmidb/`.
2. Run raw resting-state preprocessing and MI target generation across all 109 subjects:
   ```bash
   python scripts/run_checkpoint.py
   ```
3. Verify resting-state epoch sampling rate & reference (`resting_sfreq_check.csv`):
   ```bash
   python check_resting_sfreq.py
   ```
4. Extract primary 640-D spectral features and 64×64 wPLI matrices:
   ```bash
   python scripts/run_stage6_spectral.py
   python scripts/run_stage7_connectivity.py
   ```
5. Generate ±300 µV screened features:
   ```bash
   python make_screened_features.py
   ```
6. Recompute raw-EDF Task 2 / Task 4 `ICC(3,1)` and cross-task correlation:
   ```bash
   python rerun_icc_from_raw.py
   ```
7. Run the model retraining and statistics pipeline in Section 2B above.
