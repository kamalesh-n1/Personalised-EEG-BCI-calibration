import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CORR_DIR = REPO_ROOT / "outputs" / "final_ieee_access_corrections_2026"

FILES = [
    "LOSO_OOF_predictions.csv",
    "compute_revision_stats.py",
    "requirements.txt",
    "CITATION.cff",
    "README.md",
    "INSTALL_AND_REPRODUCIBILITY.md",
    "FINAL_RELEASE_METADATA.md",
    "CLAUDE_HANDOFF_README.md",
    "access_revised.tex",
    "tests/test_ieee_audit_reproducibility.py",
    "outputs/benchmark/loso_splits.json",
    "outputs/connectivity/stage7_s001/S001_R01_alpha_wpli.npy",
    "outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv",
    "outputs/revision_2026_10/ablation_oof_predictions.csv",
    "outputs/revision_2026_10/table_ablation_results.csv",
    "outputs/revision_2026_10/run_task4_ablation.py",
    "outputs/revision_2026_10/run_task5_permutation.py",
    "outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv",
    "outputs/reviewer_verification_suite/artifact_retention_sensitivity.csv",
    "outputs/final_ieee_audit_2026/artifact_cleaned_abs300_loso_predictions.csv",
    "outputs/final_ieee_audit_2026/run_grouped_loso_retrained_predictions.csv",
    "outputs/final_ieee_audit_2026/reliability_n80_vs_n109_summary.json",
    "outputs/final_ieee_audit_2026/run_stage2_3_4_artifact_and_wpli_audit.py",
    "outputs/final_ieee_audit_2026/run_stage5_run_grouped_and_reliability.py",
    "outputs/final_ieee_audit_2026/run_refit_permutations.py",
    "outputs/research/refined_target_audit/task_coherent_OOF/oof_t2_decoder_d.csv",
    "outputs/research/refined_target_audit/task_coherent_OOF/oof_t4_decoder_d.csv",
]

DIRS = [
    "src",
    "scripts",
    "configs",
]

# Add all 109 stage6 band_powers CSVs (needed for tests & script execution)
for p in sorted((REPO_ROOT / "outputs" / "features").glob("stage6_s*/*_band_powers.csv")):
    FILES.append(str(p.relative_to(REPO_ROOT)))

# Add all files in outputs/final_ieee_access_corrections_2026 except V2 handoff dir and this builder
for p in sorted(CORR_DIR.rglob("*")):
    if p.is_file() and "CLAUDE_FINAL_MANUSCRIPT_HANDOFF_V2" not in p.parts:
        FILES.append(str(p.relative_to(REPO_ROOT)))

# Add handoff guide docs at root for convenience
V2_H = CORR_DIR / "CLAUDE_FINAL_MANUSCRIPT_HANDOFF_V2"
EXTRA_MAP = {
    V2_H / "AUTHOR_CONFIRMATION_REQUIRED.md": "AUTHOR_CONFIRMATION_REQUIRED.md",
    V2_H / "MANUSCRIPT_EVIDENCE_AND_LIMITATIONS.md": "MANUSCRIPT_EVIDENCE_AND_LIMITATIONS.md",
}

def should_skip(rel_str: str) -> bool:
    parts = Path(rel_str).parts
    return "__pycache__" in parts or rel_str.endswith(".pyc") or rel_str.endswith(".pyo")

out_zip = Path(r"C:\Users\Admin\OneDrive\Desktop\results_cni\CLAUDE_FINAL_MANUSCRIPT_HANDOFF_V4.zip")
out_zip.parent.mkdir(parents=True, exist_ok=True)

seen = set()
with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for rel in FILES:
        rel_posix = rel.replace("\\", "/")
        if should_skip(rel_posix) or rel_posix in seen:
            continue
        fp = REPO_ROOT / rel
        if fp.exists():
            zf.write(fp, arcname=rel_posix)
            seen.add(rel_posix)
    for d in DIRS:
        for fp in sorted((REPO_ROOT / d).rglob("*")):
            if fp.is_file():
                rel_posix = str(fp.relative_to(REPO_ROOT)).replace("\\", "/")
                if should_skip(rel_posix) or rel_posix in seen:
                    continue
                zf.write(fp, arcname=rel_posix)
                seen.add(rel_posix)
    for src_fp, arc in EXTRA_MAP.items():
        if src_fp.exists() and arc not in seen:
            zf.write(src_fp, arcname=arc)
            seen.add(arc)

print(f"Created {out_zip} ({out_zip.stat().st_size} bytes, {len(seen)} files, 0 pycache/pyc)")
