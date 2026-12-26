# CLAUDE HANDOFF README (V2 — AUTHORITATIVE)

**USE ONLY FILES IN THIS DIRECTORY (`CLAUDE_FINAL_MANUSCRIPT_HANDOFF_V2/`).**  
**DO NOT USE** older files from `CLAUDE_FINAL_MANUSCRIPT_HANDOFF/` (V1), `outputs/final_ieee_audit_2026/`, or `Cni_Research_paper_10.pdf`.

## Directory Map
- `01_tex_reference/access_revised.tex` — Base IEEE Access LaTeX template, 38 BibTeX entries, and 5 Author Biographies (use for formatting/refs only; update all numbers/claims from `03_final_tables/` and `PERMITTED_AND_PROHIBITED_CLAIMS.md`).
- `02_ledgers/` — All frozen 109-subject and 107-subject prediction ledgers.
- `03_final_tables/` — Authoritative `FINAL_*.csv` tables (Mean Baseline `r/rho/p = NA`, matched `N=107` artifact sensitivity, quartile CIs, classified permutations).
- `04_figures/` — All 9 regenerated 300-DPI PNGs (`figure1`–`figure9`) and `regenerate_corrected_figures.py`.
- `05_source_code/` & `06_configs/` — Complete executable source (`src/`, `scripts/`, `configs/`, `requirements.txt`, `CITATION.cff`, `loso_splits.json`).
- `07_reproducibility/` — `test_ieee_audit_reproducibility.py`, `reproducibility_tests.log` (`17/17 PASSED`), `run_corrections_pipeline.log`, `ENVIRONMENT_REPORT.txt`, `SHA256_HASH_MANIFEST.txt`.
- `PERMITTED_AND_PROHIBITED_CLAIMS.md` — Auto-generated claims guide with SHA256 provenance.
- `FINAL_IEEE_ACCESS_TECHNICAL_AUDIT_V2.md` & `FINAL_EXPERIMENT_MANIFEST.yaml` — Complete audit & manifest.
- `AUTHOR_CONFIRMATION_REQUIRED.md` — Unresolved author/funding items (use `\fillin{CONFIRM: ...}`).
- `MANUSCRIPT_EVIDENCE_AND_LIMITATIONS.md` — Verified methods, limitations, and AI disclosure text.
