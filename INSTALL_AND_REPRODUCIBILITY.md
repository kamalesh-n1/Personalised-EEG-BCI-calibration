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

## 2. Two Distinct Levels of Reproducibility Verification

### Level A: Artifact-Integrity, Consistency & Claims Verification (Included & Verified)
The test suite `tests/test_ieee_audit_reproducibility.py` (**17 tests covering 20 checks**) verifies:
- Frozen ledger integrity (109 primary subjects, 107 `abs_300uV` sensitivity subjects, zero duplicates/NaNs/Infs, identical targets).
- Feature dimensions (`640-D`, `2,016-D`, `2,656-D`), LOSO fold disjointness, and training-only `StandardScaler` placement in source code.
- Exact reproduction of `S001` Ridge predictions (`alpha=100` legacy vs `alpha=1000` widened), 5-seed GCN mean (`+0.1019`), bootstrap CIs, paired comparisons, permutation `p=(b+1)/(B+1)`, quartile ordering, Mean Baseline `NA` correlations, all 9 figures, and SHA256 provenance hashes in `PERMITTED_AND_PROHIBITED_CLAIMS.md`.

**Important:** Passing these 17 artifact-integrity tests verifies output consistency and selected calculations; **it does NOT independently establish that all 109 LOSO folds and 5 GCN seeds can be regenerated from raw EEG EDFs.**

### Level B: Full End-to-End Experimental Reproduction from Raw EEG (Requires PhysioNet Data)
Raw PhysioNet EEGMMIDB EDF files (`data/raw/eegmmidb/`) are excluded from redistribution (~2.6 GB). To reproduce from scratch:
1. Download EEGMMIDB v1.0.0 (`https://physionet.org/content/eegmmidb/1.0.0/`, DOI `10.13026/C28G6P`) into `data/raw/eegmmidb/`.
2. Run preprocessing, Stage 6 spectral (`scripts/run_stage6_spectral.py`), Stage 7 connectivity (`scripts/run_stage7_connectivity.py`), MI decoding (`scripts/run_corrected_r04_r14_pipeline.py`), GCN 5-seed ablations (`outputs/revision_2026_10/run_task4_ablation.py`), sensitivity audits (`outputs/final_ieee_audit_2026/run_stage2_3_4_artifact_and_wpli_audit.py`, `run_stage5_run_grouped_and_reliability.py`), and `outputs/final_ieee_access_corrections_2026/run_corrections_pipeline.py`.
