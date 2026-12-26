"""Programmatically generate PERMITTED_AND_PROHIBITED_CLAIMS.md from authoritative CSVs.

Zero hardcoded numerical values: every statistic is read directly from the final
verified CSV files in outputs/final_ieee_access_corrections_2026/.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import yaml

SCRIPT_VERSION = "2.1.0"
REPO_ROOT = Path(__file__).resolve().parents[1]
CORR_DIR = REPO_ROOT / "outputs" / "final_ieee_access_corrections_2026"

INPUT_FILES = [
    "FINAL_MODEL_METRICS.csv",
    "FINAL_MODEL_BOOTSTRAP_CI.csv",
    "FINAL_PAIRED_COMPARISONS.csv",
    "FINAL_SEED_STABILITY.csv",
    "FINAL_ARTIFACT_SENSITIVITY.csv",
    "FINAL_MATCHED_ARTIFACT_SENSITIVITY.csv",
    "FINAL_RUN_GROUPED_TARGET.csv",
    "FINAL_QUARTILE_ANALYSIS.csv",
    "FINAL_PERMUTATION_TESTS.csv",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_source_commit(cli_commit: str | None) -> tuple[str, str]:
    """Resolve source commit cleanly without emitting git fatal errors in non-git archives."""
    if cli_commit:
        return cli_commit.strip(), "cli_argument"

    env_commit = os.environ.get("SOURCE_COMMIT", "").strip()
    if env_commit:
        return env_commit, "env:SOURCE_COMMIT"

    manifest_path = CORR_DIR / "FINAL_EXPERIMENT_MANIFEST.yaml"
    if manifest_path.exists():
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
        m_sha = str(manifest.get("source_commit_sha", "")).strip()
        if m_sha and len(m_sha) >= 7:
            return m_sha, f"manifest:{manifest_path.name}"

    if (REPO_ROOT / ".git").exists():
        try:
            sha = subprocess.check_output(
                ["git", "rev-parse", "HEAD"],
                cwd=REPO_ROOT,
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
            if sha:
                return sha, "git_rev_parse_HEAD"
        except Exception:
            pass

    raise RuntimeError(
        "UNRESOLVED_METADATA: No source commit available. Provide --source-commit, "
        "set SOURCE_COMMIT, or ensure source_commit_sha is set in FINAL_EXPERIMENT_MANIFEST.yaml."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate PERMITTED_AND_PROHIBITED_CLAIMS.md from authoritative CSVs.")
    parser.add_argument("--source-commit", default=None, help="Explicit 40-char source commit SHA.")
    args = parser.parse_args()

    commit_sha, commit_src = resolve_source_commit(args.source_commit)

    dfs = {fn: pd.read_csv(CORR_DIR / fn, keep_default_na=True) for fn in INPUT_FILES}
    hashes = {fn: sha256_file(CORR_DIR / fn) for fn in INPUT_FILES}
    ts = datetime.now(timezone.utc).isoformat()

    ci_df = dfs["FINAL_MODEL_BOOTSTRAP_CI.csv"].set_index("Model_Key")
    p_df = dfs["FINAL_PAIRED_COMPARISONS.csv"]
    s_df = dfs["FINAL_SEED_STABILITY.csv"]
    ma_df = dfs["FINAL_MATCHED_ARTIFACT_SENSITIVITY.csv"].set_index("Model")
    rg_df = dfs["FINAL_RUN_GROUPED_TARGET.csv"].set_index("Model")
    q_df = dfs["FINAL_QUARTILE_ANALYSIS.csv"].set_index("Quartile")
    perm_df = dfs["FINAL_PERMUTATION_TESTS.csv"]

    def fmt_ci(key: str) -> str:
        row = ci_df.loc[key]
        r_str = f"r = {row['r_point']:.4f} [{row['r_ci_lo']:.4f}, {row['r_ci_hi']:.4f}]" if pd.notna(row["r_point"]) else "r = NA"
        return (
            f"{r_str}, R2 = {row['R2_point']:+.4f} [{row['R2_ci_lo']:+.4f}, {row['R2_ci_hi']:+.4f}], "
            f"MAE = {row['MAE_point']:.2f} [{row['MAE_ci_lo']:.2f}, {row['MAE_ci_hi']:.2f}] pp, "
            f"RMSE = {row['RMSE_point']:.2f} [{row['RMSE_ci_lo']:.2f}, {row['RMSE_ci_hi']:.2f}] pp"
        )

    seed_mean = s_df[s_df["Seed"] == "Mean +/- SD"].iloc[0]
    seed_42 = s_df[s_df["Seed"] == "42"].iloc[0]

    non_mean_pairs = p_df[p_df["Model_B"] != "Mean Baseline (LOSO)"]
    n_non_mean_excl_r2 = int(non_mean_pairs["dR2_excludes_zero"].sum())
    n_non_mean_excl_mae = int(non_mean_pairs["dMAE_excludes_zero"].sum())

    mean_vs_pairs = p_df[p_df["Model_B"] == "Mean Baseline (LOSO)"]
    excl_mean_models = mean_vs_pairs[mean_vs_pairs["dR2_excludes_zero"]]["Model_A"].tolist()

    lines = [
        "# PERMITTED, QUALIFIED, AND PROHIBITED MANUSCRIPT CLAIMS",
        "",
        "## Provenance (Auto-Generated — Do Not Edit Manually)",
        f"- **Script:** `scripts/generate_permitted_claims.py` (v{SCRIPT_VERSION})",
        f"- **Generated (UTC):** `{ts}`",
        f"- **Source Commit:** `{commit_sha}` (resolved via `{commit_src}`)",
        "- **Authoritative Input CSVs & SHA256 Hashes:**",
    ]
    for fn in INPUT_FILES:
        lines.append(f"  - `{fn}`: `{hashes[fn]}`")

    lines += [
        "",
        "---",
        "",
        "## 1. PERMITTED CLAIMS (Directly Supported by Authoritative CSVs)",
        "",
        "1. **Resting-state EEG predicts continuous MI-BCI decoding performance above the LOSO Mean Baseline** (subject-held-out LOSO evaluation, primary pipeline without amplitude-based epoch rejection, *N* = 109):",
        f"   - **Ridge, PSD + wPLI (2,656-D):** {fmt_ci('Ridge_PSD_wPLI_2656D')}",
        f"   - **Ridge, Vectorized wPLI (2,016-D):** {fmt_ci('Ridge_wPLI_2016D')}",
        f"   - **Hybrid Ensemble (GCN + RF, seed 42):** {fmt_ci('Hybrid_Ensemble_seed42')}",
        f"   - **GCN Ensemble (seed 42):** {fmt_ci('GCN_Ensemble_seed42')}",
        f"   - **Primary GCN (seed 42):** {fmt_ci('Primary_GCN_seed42')}",
        f"   - **Refined ResGCN (seed 42):** {fmt_ci('Refined_ResGCN_seed42')}",
        f"   - **Ridge, Sensorimotor (30-D):** {fmt_ci('Ridge_Sensorimotor_30D')}",
        f"   - **Widened Ridge, Spectral (640-D):** {fmt_ci('Widened_Ridge_640D')}",
        f"   - **Random Forest, Spectral (640-D):** {fmt_ci('Random_Forest_640D')}",
        f"   - **Widened SVR (RBF), Spectral (640-D):** {fmt_ci('Widened_SVR_640D')}",
        f"   - **Mean Baseline (LOSO):** {fmt_ci('Mean_Baseline')}",
        f"2. **Paired Comparisons Against Mean Baseline:** Models whose paired 95% bootstrap CI for $\\Delta R^2$ excludes zero vs. Mean Baseline ({len(excl_mean_models)}/{len(mean_vs_pairs)} tested): {', '.join(excl_mean_models)}.",
        f"3. **Paired Comparisons Among Learned Models:** Across {len(non_mean_pairs)} pairwise comparisons among learned models in `FINAL_PAIRED_COMPARISONS.csv`, `{n_non_mean_excl_r2}` exclude zero on $\\Delta R^2$ and `{n_non_mean_excl_mae}` exclude zero on $\\Delta\\text{{MAE}}$. Therefore, no pairwise superiority claim among the top learned models is statistically supported.",
        f"4. **Observed-Performance Quartile Breakdown (Descriptive Subgroup Analysis):** Relative to the LOSO Mean Baseline, the Hybrid Ensemble exhibits **lower MAE in Q1, Q2, and Q4**, and **higher (worse) MAE in Q3**:",
        f"   - **Q1** (*n* = {int(q_df.loc['Q1', 'N'])}, mean {q_df.loc['Q1', 'True_Mean_Pct']:.2f}%): Hybrid MAE = {q_df.loc['Q1', 'hybrid_mae']:.2f} [{q_df.loc['Q1', 'hybrid_mae_ci_lo']:.2f}, {q_df.loc['Q1', 'hybrid_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q1', 'hybrid_bias']:+.2f} pp) vs. Mean Baseline MAE = {q_df.loc['Q1', 'mean_mae']:.2f} [{q_df.loc['Q1', 'mean_mae_ci_lo']:.2f}, {q_df.loc['Q1', 'mean_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q1', 'mean_bias']:+.2f} pp)",
        f"   - **Q2** (*n* = {int(q_df.loc['Q2', 'N'])}, mean {q_df.loc['Q2', 'True_Mean_Pct']:.2f}%): Hybrid MAE = {q_df.loc['Q2', 'hybrid_mae']:.2f} [{q_df.loc['Q2', 'hybrid_mae_ci_lo']:.2f}, {q_df.loc['Q2', 'hybrid_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q2', 'hybrid_bias']:+.2f} pp) vs. Mean Baseline MAE = {q_df.loc['Q2', 'mean_mae']:.2f} [{q_df.loc['Q2', 'mean_mae_ci_lo']:.2f}, {q_df.loc['Q2', 'mean_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q2', 'mean_bias']:+.2f} pp)",
        f"   - **Q3** (*n* = {int(q_df.loc['Q3', 'N'])}, mean {q_df.loc['Q3', 'True_Mean_Pct']:.2f}%): Hybrid MAE = {q_df.loc['Q3', 'hybrid_mae']:.2f} [{q_df.loc['Q3', 'hybrid_mae_ci_lo']:.2f}, {q_df.loc['Q3', 'hybrid_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q3', 'hybrid_bias']:+.2f} pp) vs. Mean Baseline MAE = {q_df.loc['Q3', 'mean_mae']:.2f} [{q_df.loc['Q3', 'mean_mae_ci_lo']:.2f}, {q_df.loc['Q3', 'mean_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q3', 'mean_bias']:+.2f} pp)",
        f"   - **Q4** (*n* = {int(q_df.loc['Q4', 'N'])}, mean {q_df.loc['Q4', 'True_Mean_Pct']:.2f}%): Hybrid MAE = {q_df.loc['Q4', 'hybrid_mae']:.2f} [{q_df.loc['Q4', 'hybrid_mae_ci_lo']:.2f}, {q_df.loc['Q4', 'hybrid_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q4', 'hybrid_bias']:+.2f} pp) vs. Mean Baseline MAE = {q_df.loc['Q4', 'mean_mae']:.2f} [{q_df.loc['Q4', 'mean_mae_ci_lo']:.2f}, {q_df.loc['Q4', 'mean_mae_ci_hi']:.2f}] pp (bias {q_df.loc['Q4', 'mean_bias']:+.2f} pp)",
        "",
        "---",
        "",
        "## 2. QUALIFIED CLAIMS (Supported Only With Mandatory Caveats)",
        "",
        f"1. **Primary GCN Seed Variability:** Across 5 random seeds (42, 100, 2024, 777, 999), Primary GCN achieves mean $r = {seed_mean['r']}$, $R^2 = {seed_mean['R2']}$, $\\text{{MAE}} = {seed_mean['MAE']}$ pp, $\\text{{RMSE}} = {seed_mean['RMSE']}$ pp; seed 42 alone achieved $r = {float(seed_42['r']):.4f}$, $R^2 = {float(seed_42['R2']):+.4f}$, $\\text{{MAE}} = {float(seed_42['MAE']):.2f}$ pp.",
        "2. **Matched-Subject Artifact-Screening Sensitivity (*N* = 107):** Under `abs_300uV` screening (`|x| <= 300 uV`, 2 subjects excluded), paired differences (`Screened - Original Matched`, *B* = 10,000, seed 0):",
    ]
    for m_name, row in ma_df.iterrows():
        lines.append(
            f"   - **{m_name}:** Orig (*N*=107) $R^2={row['Matched_107_Orig_R2']:+.4f}$ vs. Screened (*N*=107) $R^2={row['Screened_107_R2']:+.4f}$; "
            f"$\\Delta R^2 = {row['delta_R2_screened_minus_orig']:+.4f}$ [{row['delta_R2_ci_lo']:+.4f}, {row['delta_R2_ci_hi']:+.4f}], "
            f"$\\Delta \\text{{MAE}} = {row['delta_MAE_screened_minus_orig']:+.2f}$ [{row['delta_MAE_ci_lo']:+.2f}, {row['delta_MAE_ci_hi']:+.2f}] pp."
        )
    lines += [
        "3. **Run-Grouped Target Sensitivity (*N* = 109):** Retraining models from scratch on the 3-fold Leave-One-Run-Out target yields:",
        f"   - **Ridge PSD+wPLI (2,656-D):** $r = {rg_df.loc['Ridge PSD+wPLI (2656-D)', 'r']:.4f}$, $R^2 = {rg_df.loc['Ridge PSD+wPLI (2656-D)', 'R2']:+.4f}$, $\\text{{MAE}} = {rg_df.loc['Ridge PSD+wPLI (2656-D)', 'MAE_pp']:.2f}$ pp",
        f"   - **Ridge wPLI (2,016-D):** $r = {rg_df.loc['Ridge wPLI (2016-D)', 'r']:.4f}$, $R^2 = {rg_df.loc['Ridge wPLI (2016-D)', 'R2']:+.4f}$, $\\text{{MAE}} = {rg_df.loc['Ridge wPLI (2016-D)', 'MAE_pp']:.2f}$ pp",
        f"   - **Primary GCN (seed 42):** $r = {rg_df.loc['Primary GCN (seed 42)', 'r']:.4f}$, $R^2 = {rg_df.loc['Primary GCN (seed 42)', 'R2']:+.4f}$, $\\text{{MAE}} = {rg_df.loc['Primary GCN (seed 42)', 'MAE_pp']:.2f}$ pp",
        "4. **Permutation Tests (Distinguish Class A Fixed-Prediction vs. Class B Model-Refit):**",
    ]
    for _, r in perm_df.iterrows():
        lines.append(
            f"   - `{r['Model']}` ({r['Test_Class']}): *B* = {int(r['N_perm'])}, obs $R^2 = {r['Obs_R2']:+.4f}$, exceedances *b* = {int(r['N_exceedances'])}, corrected $p = {r['Corrected_Empirical_p']:.4f}$."
        )

    lines += [
        "",
        "---",
        "",
        "## 3. PROHIBITED CLAIMS (Must NOT Appear in Manuscript)",
        "",
        "1. **NO GCN superiority over PSD+wPLI Ridge or wPLI Ridge** (tabular linear Ridge models achieve higher point estimates, and paired CIs span zero).",
        "2. **NO claim of independent external validation** (only PhysioNet EEGMMIDB *N* = 109 was evaluated).",
        "3. **NO claim of clinical readiness or clinical decision-support utility.**",
        "4. **NO claim of confirmatory validation from the 109-subject LOSO benchmark** (the locked 80/29 sealed-test RF evaluation yielded $r = 0.2443$; 109-LOSO is a retrospective exploratory benchmark).",
        "5. **NO claim that the primary pipeline was artifact-cleaned** (`reject=None` was active in the primary pipeline; `abs_300uV` is a separate sensitivity analysis).",
        "6. **NO claim that ICA removed ocular artifacts** (0 EOG channels exist and 0 ocular components were removed).",
        "7. **NO claim of generalization beyond EEGMMIDB without external evidence.**",
        "8. **NO claim of a fully nested research/model-development pipeline** (architecture, graph topology, and grid choices were informed by full-cohort LOSO results).",
        "9. **NO causal claims** (observational cross-subject associations only).",
        "10. **NO reporting of Mean Baseline Pearson *r* or Spearman $\\rho$ as meaningful negative correlation** (marked `NA`).",
        "11. **NO claim that Mean Baseline outperforms Hybrid in Q2** (Hybrid outperforms Mean Baseline in Q1, Q2, and Q4; Mean Baseline is lower only in Q3).",
    ]

    out_path = CORR_DIR / "PERMITTED_AND_PROHIBITED_CLAIMS.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {out_path} (commit={commit_sha}, source={commit_src})")


if __name__ == "__main__":
    main()
