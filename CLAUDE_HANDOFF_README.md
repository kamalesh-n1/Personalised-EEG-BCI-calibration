# CLAUDE HANDOFF README (V3 — EXECUTABLE REPOSITORY STRUCTURE)

**USE THIS V3 ARCHIVE (`CLAUDE_FINAL_MANUSCRIPT_HANDOFF_V3.zip`).**  
Unlike V2, V3 **preserves the exact original repository layout** (`LOSO_OOF_predictions.csv`, `outputs/`, `configs/`, `src/`, `scripts/`, `tests/`) so all scripts and tests execute directly from the extracted root with zero path changes, and contains zero `__pycache__` or `.pyc` files.

## Authoritative Files for Claude
- **Manuscript Claims (Auto-Generated):** `outputs/final_ieee_access_corrections_2026/PERMITTED_AND_PROHIBITED_CLAIMS.md`
- **Technical Audit:** `outputs/final_ieee_access_corrections_2026/FINAL_IEEE_ACCESS_TECHNICAL_AUDIT_V3.md`
- **Experiment Manifest:** `outputs/final_ieee_access_corrections_2026/FINAL_EXPERIMENT_MANIFEST.yaml`
- **Final Authoritative CSVs:** `outputs/final_ieee_access_corrections_2026/FINAL_*.csv`
- **Final 9 Figures:** `outputs/final_ieee_access_corrections_2026/figures/figure1_overall_framework.png` – `figure9_absolute_error_distribution.png`
- **Frozen Prediction Ledgers:** `LOSO_OOF_predictions.csv`, `outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv`, `outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv`, `outputs/revision_2026_10/ablation_oof_predictions.csv`, `outputs/final_ieee_audit_2026/artifact_cleaned_abs300_loso_predictions.csv`, `outputs/final_ieee_audit_2026/run_grouped_loso_retrained_predictions.csv`
- **Author & Publication Details:** `AUTHOR_CONFIRMATION_REQUIRED.md`, `MANUSCRIPT_EVIDENCE_AND_LIMITATIONS.md`, `INSTALL_AND_REPRODUCIBILITY.md`, `access_revised.tex` (for IEEE Access class/BibTeX/bios only — never copy old numbers from it).
