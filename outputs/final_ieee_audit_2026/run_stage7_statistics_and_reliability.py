import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
import scipy.stats as stats
from sklearn.metrics import balanced_accuracy_score

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# 1. RELIABILITY: N=80 (Development) vs N=109 (Full Cohort)
# ---------------------------------------------------------------------------
dev_subs = set(yaml.safe_load((REPO_ROOT / "configs" / "development_cohort_v1.yaml").read_text()))
df_t2 = pd.read_csv(REPO_ROOT / "outputs" / "research" / "refined_target_audit" / "task_coherent_OOF" / "oof_t2_decoder_d.csv")
df_t4 = pd.read_csv(REPO_ROOT / "outputs" / "research" / "refined_target_audit" / "task_coherent_OOF" / "oof_t4_decoder_d.csv")
df_comp = pd.read_csv(REPO_ROOT / "outputs" / "research" / "refined_target_audit" / "task_coherent_OOF" / "oof_composite_decoder_d.csv")

# Also load per-subject trial-level OOF predictions from outputs/targets/stage3_s* if present
targets_dir = REPO_ROOT / "outputs" / "targets"
t2_runs = {"R04", "R08", "R12"}
t4_runs = {"R06", "R10", "R14"}

# Compute split-half reliability across 100 random 50/50 splits of trials per subject
rng_sh = np.random.default_rng(42)
sub_trials = {}
for sub in df_comp["subject_id"]:
    f_oof = targets_dir / f"stage3_{sub.lower()}" / f"{sub}_oof_predictions.csv"
    if f_oof.exists():
        sub_trials[sub] = pd.read_csv(f_oof)

print(f"Found trial-level OOF files for {len(sub_trials)}/109 subjects.")

def compute_split_half_for_cohort(subs_subset, n_splits=100):
    sb_t2, sb_t4, sb_comp = [], [], []
    for _ in range(n_splits):
        t2_a, t2_b, t4_a, t4_b, c_a, c_b = [], [], [], [], [], []
        for s in subs_subset:
            df_s = sub_trials[s]
            d2 = df_s[df_s["run_id"].isin(t2_runs)]
            d4 = df_s[df_s["run_id"].isin(t4_runs)]
            # Fallback if stage3_oof only has one task or all runs
            if len(d2) >= 4 and len(d4) >= 4:
                idx2 = rng_sh.permutation(len(d2))
                h2 = len(idx2) // 2
                ba2_a = balanced_accuracy_score(d2["true_label"].values[idx2[:h2]], d2["predicted_label"].values[idx2[:h2]])
                ba2_b = balanced_accuracy_score(d2["true_label"].values[idx2[h2:2*h2]], d2["predicted_label"].values[idx2[h2:2*h2]])
                idx4 = rng_sh.permutation(len(d4))
                h4 = len(idx4) // 2
                ba4_a = balanced_accuracy_score(d4["true_label"].values[idx4[:h4]], d4["predicted_label"].values[idx4[:h4]])
                ba4_b = balanced_accuracy_score(d4["true_label"].values[idx4[h4:2*h4]], d4["predicted_label"].values[idx4[h4:2*h4]])
                t2_a.append(ba2_a); t2_b.append(ba2_b)
                t4_a.append(ba4_a); t4_b.append(ba4_b)
                c_a.append(0.5 * (ba2_a + ba4_a)); c_b.append(0.5 * (ba2_b + ba4_b))
        if len(c_a) >= 10:
            r2 = np.corrcoef(t2_a, t2_b)[0, 1]
            r4 = np.corrcoef(t4_a, t4_b)[0, 1]
            rc = np.corrcoef(c_a, c_b)[0, 1]
            sb_t2.append(2 * r2 / (1 + r2))
            sb_t4.append(2 * r4 / (1 + r4))
            sb_comp.append(2 * rc / (1 + rc))
    return {
        "n_subjects_with_both_tasks": len(c_a) if sb_comp else 0,
        "sb_t2_mean": float(np.mean(sb_t2)) if sb_t2 else np.nan,
        "sb_t4_mean": float(np.mean(sb_t4)) if sb_t4 else np.nan,
        "sb_comp_mean": float(np.mean(sb_comp)) if sb_comp else np.nan,
        "sb_comp_ci95": [float(x) for x in np.percentile(sb_comp, [2.5, 97.5])] if sb_comp else [np.nan, np.nan],
    }

all_subs = df_comp["subject_id"].tolist()
dev_list = [s for s in all_subs if s in dev_subs]
sh_80 = compute_split_half_for_cohort(dev_list)
sh_109 = compute_split_half_for_cohort(all_subs)

# Cross-task correlation on N=80 and N=109
m80 = df_t2["subject_id"].isin(dev_subs)
r_ct_80, p_ct_80 = stats.pearsonr(df_t2.loc[m80, "true_target"], df_t4.loc[m80, "true_target"])
r_ct_109, p_ct_109 = stats.pearsonr(df_t2["true_target"], df_t4["true_target"])

rel_summary = {
    "N80_development": {**sh_80, "cross_task_r": float(r_ct_80), "cross_task_p": float(p_ct_80)},
    "N109_full": {**sh_109, "cross_task_r": float(r_ct_109), "cross_task_p": float(p_ct_109)},
}
(OUT_DIR / "reliability_n80_vs_n109_summary.json").write_text(json.dumps(rel_summary, indent=2))
print("Reliability Summary (N=80 vs N=109):", json.dumps(rel_summary, indent=2))

# ---------------------------------------------------------------------------
# 2. REBUILD ALL STATISTICAL TABLES (B=10000 & B=1000, Seed 0)
# ---------------------------------------------------------------------------
oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv")
abl = pd.read_csv(REPO_ROOT / "outputs" / "revision_2026_10" / "ablation_oof_predictions.csv")
y = oof["actual_mi_accuracy"].to_numpy(float)

models = {
    "Ridge_PSD_wPLI_2656D": ("Ridge, PSD + wPLI (2,656-D)", exp["pred_ridge_psd_wpli_2656d"].to_numpy(float)),
    "Ridge_wPLI_2016D": ("Ridge, Vectorized wPLI (2,016-D)", exp["pred_ridge_wpli_2016d"].to_numpy(float)),
    "Hybrid_Ensemble_seed42": ("Hybrid Ensemble (GCN + RF, seed 42)", oof["pred_gcn_rf_hybrid"].to_numpy(float)),
    "GCN_Ensemble_seed42": ("GCN Ensemble (seed 42)", oof["pred_gcn_ensemble"].to_numpy(float)),
    "Primary_GCN_seed42": ("Primary GCN (seed 42)", oof["pred_base_gcn_alpha"].to_numpy(float)),
    "Refined_ResGCN_seed42": ("Refined ResGCN (seed 42)", oof["pred_resgcn_dual_band"].to_numpy(float)),
    "Ridge_Sensorimotor_30D": ("Ridge, Sensorimotor (30-D)", exp["pred_ridge_sensorimotor_30d"].to_numpy(float)),
    "Widened_Ridge_640D": ("Widened Ridge, Spectral (640-D)", exp["pred_ridge_spectral_widened_640d"].to_numpy(float)),
    "Random_Forest_640D": ("Random Forest, Spectral (640-D)", oof["pred_rf_spectral"].to_numpy(float)),
    "Widened_SVR_640D": ("Widened SVR (RBF), Spectral (640-D)", exp["pred_svr_spectral_widened_640d"].to_numpy(float)),
    "Legacy_Ridge_alpha100": ("Legacy Ridge (640-D, fixed alpha=100)", oof["pred_ridge_spectral"].to_numpy(float)),
    "Mean_Baseline": ("Mean Baseline (LOSO)", (y.sum() - y) / (len(y) - 1)),
}

def calc_metrics(yt, yp):
    if np.std(yp) == 0:
        r, p, rho = np.nan, np.nan, np.nan
    else:
        r, p = stats.pearsonr(yt, yp)
        rho, _ = stats.spearmanr(yt, yp)
    err = yt - yp
    r2 = 1.0 - np.sum(err**2) / np.sum((yt - yt.mean())**2)
    mae = 100.0 * np.mean(np.abs(err))
    rmse = 100.0 * np.sqrt(np.mean(err**2))
    return dict(r=float(r), p=float(p), rho=float(rho), R2=float(r2), MAE=float(mae), RMSE=float(rmse))

B = 10000
rng = np.random.default_rng(0)
boot_idx = rng.integers(0, len(y), size=(B, len(y)))

boot_cache = {}
metrics_rows = []
ci_rows = []

for key, (label, p) in models.items():
    pt = calc_metrics(y, p)
    metrics_rows.append({"Model_Key": key, "Model_Name": label, **pt})
    b_list = [calc_metrics(y[ii], p[ii]) for ii in boot_idx]
    boot_cache[key] = b_list
    rec = {"Model_Key": key, "Model_Name": label}
    for m in ["r", "rho", "R2", "MAE", "RMSE"]:
        vals = [b[m] for b in b_list]
        lo, hi = np.percentile(vals, [2.5, 97.5]) if not np.all(np.isnan(vals)) else (np.nan, np.nan)
        rec[f"{m}_point"] = pt[m]
        rec[f"{m}_ci_lo"] = float(lo)
        rec[f"{m}_ci_hi"] = float(hi)
    ci_rows.append(rec)

pd.DataFrame(metrics_rows).to_csv(OUT_DIR / "FINAL_MODEL_METRICS.csv", index=False)
pd.DataFrame(ci_rows).to_csv(OUT_DIR / "FINAL_MODEL_BOOTSTRAP_CI.csv", index=False)

# Paired Comparisons (first minus second)
pairs = [
    ("Ridge_PSD_wPLI_2656D", "Ridge_wPLI_2016D"),
    ("Ridge_PSD_wPLI_2656D", "Primary_GCN_seed42"),
    ("Ridge_PSD_wPLI_2656D", "Hybrid_Ensemble_seed42"),
    ("Ridge_wPLI_2016D", "Primary_GCN_seed42"),
    ("Primary_GCN_seed42", "Widened_Ridge_640D"),
    ("Hybrid_Ensemble_seed42", "Widened_Ridge_640D"),
    ("Primary_GCN_seed42", "Random_Forest_640D"),
    ("Hybrid_Ensemble_seed42", "Random_Forest_640D"),
    ("Ridge_PSD_wPLI_2656D", "Mean_Baseline"),
    ("Ridge_wPLI_2016D", "Mean_Baseline"),
    ("Hybrid_Ensemble_seed42", "Mean_Baseline"),
    ("Primary_GCN_seed42", "Mean_Baseline"),
    ("Widened_Ridge_640D", "Mean_Baseline"),
    ("Random_Forest_640D", "Mean_Baseline"),
    ("Widened_SVR_640D", "Mean_Baseline"),
]

paired_rows = []
for k1, k2 in pairs:
    pt1 = calc_metrics(y, models[k1][1])
    pt2 = calc_metrics(y, models[k2][1])
    b1, b2 = boot_cache[k1], boot_cache[k2]
    rec = {"Model_A": models[k1][0], "Model_B": models[k2][0]}
    for m in ["R2", "MAE", "RMSE"]:
        d_pt = pt1[m] - pt2[m]
        diffs = [x[m] - z[m] for x, z in zip(b1, b2)]
        lo, hi = np.percentile(diffs, [2.5, 97.5])
        rec[f"d{m}_point"] = float(d_pt)
        rec[f"d{m}_ci_lo"] = float(lo)
        rec[f"d{m}_ci_hi"] = float(hi)
        rec[f"d{m}_excludes_zero"] = bool(lo > 0 or hi < 0)
    paired_rows.append(rec)

pd.DataFrame(paired_rows).to_csv(OUT_DIR / "FINAL_PAIRED_COMPARISONS.csv", index=False)

# Seed stability table
seed_rows = []
for s in [42, 100, 2024, 777, 999]:
    ps = abl[f"primary_gcn_seed_{s}"].to_numpy(float)
    m = calc_metrics(y, ps)
    seed_rows.append({"Seed": str(s), **m})
df_seeds = pd.DataFrame(seed_rows)
mean_row = {
    "Seed": "Mean +/- SD",
    "r": f"{df_seeds['r'].mean():.4f} +/- {df_seeds['r'].std():.4f}",
    "p": "--",
    "rho": f"{df_seeds['rho'].mean():.4f} +/- {df_seeds['rho'].std():.4f}",
    "R2": f"{df_seeds['R2'].mean():+.4f} +/- {df_seeds['R2'].std():.4f}",
    "MAE": f"{df_seeds['MAE'].mean():.2f} +/- {df_seeds['MAE'].std():.2f}",
    "RMSE": f"{df_seeds['RMSE'].mean():.2f} +/- {df_seeds['RMSE'].std():.2f}",
}
pd.concat([df_seeds, pd.DataFrame([mean_row])], ignore_index=True).to_csv(OUT_DIR / "FINAL_SEED_STABILITY.csv", index=False)

# Quartile Analysis & Calibration (Hybrid, Primary GCN, PSD+wPLI Ridge, Mean Baseline)
q_edges = np.quantile(y, [0.0, 0.25, 0.5, 0.75, 1.0])
q_rows = []
for qi in range(4):
    lo, hi = q_edges[qi], q_edges[qi + 1]
    mask = (y >= lo) & (y <= hi if qi == 3 else y < hi)
    rec = {
        "Quartile": f"Q{qi+1}",
        "N": int(mask.sum()),
        "True_Mean_Pct": float(100 * y[mask].mean()),
        "True_Min_Pct": float(100 * y[mask].min()),
        "True_Max_Pct": float(100 * y[mask].max()),
    }
    for short, mkey in [("psd_wpli_ridge", "Ridge_PSD_wPLI_2656D"), ("hybrid", "Hybrid_Ensemble_seed42"), ("gcn", "Primary_GCN_seed42"), ("mean", "Mean_Baseline")]:
        pred_q = models[mkey][1][mask]
        rec[f"{short}_mae"] = float(100 * np.mean(np.abs(y[mask] - pred_q)))
        rec[f"{short}_bias"] = float(100 * np.mean(pred_q - y[mask]))
    q_rows.append(rec)
pd.DataFrame(q_rows).to_csv(OUT_DIR / "FINAL_QUARTILE_ANALYSIS.csv", index=False)

print("Saved FINAL_MODEL_METRICS.csv, FINAL_MODEL_BOOTSTRAP_CI.csv, FINAL_PAIRED_COMPARISONS.csv, FINAL_SEED_STABILITY.csv, FINAL_QUARTILE_ANALYSIS.csv")
