"""Tasks 6 & 8: Rebuild Hybrid (seed-42 GCN + new RF), recompute all 10,000-resample
bootstrap CIs (seed 0), paired differences, matched N=107 comparison, quartile &
calibration tables, rungroup & ablation summaries, old-vs-new comparison, and
regenerate prediction-dependent figures (Figures 4-9).
"""
from pathlib import Path
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = Path("rerun_figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)
OLD_DIR = Path("outputs/final_ieee_access_corrections_2026")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# Load new rerun outputs
tab_p = pd.read_csv("rerun_tabular_primary.csv")
tab_rg = pd.read_csv("rerun_tabular_rungroup.csv")
tab_sc = pd.read_csv("rerun_tabular_screened.csv")
gcn_p = pd.read_csv("rerun_gcn_primary.csv")
gcn_rg = pd.read_csv("rerun_gcn_rungroup.csv")
gcn_sc = pd.read_csv("rerun_gcn_screened.csv")
abl = pd.read_csv("rerun_graph_ablations.csv")

# Load unchanged frozen references (SVR, Sensorimotor, ResGCN, GCN Ensemble, Legacy Ridge, Node MLP, RF wPLI)
oof_old = pd.read_csv("LOSO_OOF_predictions.csv")
exp_old = pd.read_csv("outputs/reviewer_verification_suite/verified_expanded_baselines_loso.csv")
abl_old = pd.read_csv("outputs/revision_2026_10/ablation_oof_predictions.csv")
rg_old = pd.read_csv("outputs/final_ieee_audit_2026/run_grouped_target_sensitivity.csv") if Path("outputs/final_ieee_audit_2026/run_grouped_target_sensitivity.csv").exists() else None

assert (tab_p["subject_id"] == gcn_p["subject_id"]).all()
assert (tab_p["subject_id"] == oof_old["subject_id"]).all()
assert (tab_rg["subject_id"] == gcn_rg["subject_id"]).all()
assert (tab_sc["subject_id"] == gcn_sc["subject_id"]).all()

y_p = tab_p["y"].to_numpy(float)
y_rg = tab_rg["y"].to_numpy(float)
y_sc = tab_sc["y"].to_numpy(float)

# Task 6: Rebuild Hybrid = 0.5 * (gcn_seed_42 + rf_spectral)
hyb_p = 0.5 * (gcn_p["gcn_seed_42"].to_numpy(float) + tab_p["rf_spectral"].to_numpy(float))
hyb_rg = 0.5 * (gcn_rg["gcn_seed_42"].to_numpy(float) + tab_rg["rf_spectral"].to_numpy(float))
hyb_sc = 0.5 * (gcn_sc["gcn_seed_42"].to_numpy(float) + tab_sc["rf_spectral"].to_numpy(float))

pd.DataFrame({
    "subject_id": tab_p["subject_id"],
    "y_primary": y_p,
    "gcn_seed_42_primary": gcn_p["gcn_seed_42"],
    "rf_spectral_primary": tab_p["rf_spectral"],
    "hybrid_primary": hyb_p,
    "y_rungroup": y_rg,
    "gcn_seed_42_rungroup": gcn_rg["gcn_seed_42"],
    "rf_spectral_rungroup": tab_rg["rf_spectral"],
    "hybrid_rungroup": hyb_rg,
}).to_csv("rerun_hybrid_predictions.csv", index=False)


def calc_metrics(yt, yp, is_mean=False):
    err = yt - yp
    r2 = float(1.0 - np.sum(err ** 2) / np.sum((yt - yt.mean()) ** 2))
    mae = float(100.0 * np.mean(np.abs(err)))
    rmse = float(100.0 * np.sqrt(np.mean(err ** 2)))
    if is_mean:
        return dict(r=np.nan, rho=np.nan, R2=r2, MAE=mae, RMSE=rmse)
    r = float(np.corrcoef(yt, yp)[0, 1]) if np.std(yp) > 1e-12 else 0.0
    rho = float(stats.spearmanr(yt, yp)[0]) if np.std(yp) > 1e-12 else 0.0
    return dict(r=r, rho=rho, R2=r2, MAE=mae, RMSE=rmse)


def boot_ci(yt, models_dict, n_boot=10000, seed=0):
    rng = np.random.default_rng(seed)
    n = len(yt)
    idx = rng.integers(0, n, size=(n_boot, n))
    rows = []
    boot_store = {}
    for key, (label, yp, is_mean) in models_dict.items():
        pt = calc_metrics(yt, yp, is_mean=is_mean)
        b_list = [calc_metrics(yt[b], yp[b], is_mean=is_mean) for b in idx]
        boot_store[key] = (pt, b_list)
        row = {"Model_Key": key, "Model": label, "Is_Mean_Baseline": is_mean}
        for m in ["r", "rho", "R2", "MAE", "RMSE"]:
            row[f"{m}_point"] = pt[m]
            if is_mean and m in ("r", "rho"):
                row[f"{m}_ci_lo"] = np.nan
                row[f"{m}_ci_hi"] = np.nan
            else:
                vals = [b[m] for b in b_list]
                row[f"{m}_ci_lo"] = float(np.percentile(vals, 2.5))
                row[f"{m}_ci_hi"] = float(np.percentile(vals, 97.5))
        rows.append(row)
    return pd.DataFrame(rows), boot_store, idx


mean_p = (y_p.sum() - y_p) / (len(y_p) - 1)
mean_rg = (y_rg.sum() - y_rg) / (len(y_rg) - 1)
mean_sc = (y_sc.sum() - y_sc) / (len(y_sc) - 1)

primary_models = {
    "Ridge_PSD_wPLI_2656D": ("Ridge, PSD+wPLI (2656)", tab_p["ridge_combined"].to_numpy(float), False),
    "Ridge_wPLI_2016D": ("Ridge, wPLI (2016)", tab_p["ridge_wpli"].to_numpy(float), False),
    "Primary_GCN_seed42": ("Primary GCN (seed 42)", gcn_p["gcn_seed_42"].to_numpy(float), False),
    "Hybrid_Ensemble_seed42": ("Hybrid (GCN+RF, seed 42)", hyb_p, False),
    "GCN_Ensemble_seed42": ("GCN ensemble (frozen)", oof_old["pred_gcn_ensemble"].to_numpy(float), False),
    "Refined_ResGCN_seed42": ("Dual-band ResGCN (frozen)", oof_old["pred_resgcn_dual_band"].to_numpy(float), False),
    "Ridge_Sensorimotor_30D": ("Ridge, sensorimotor (30)", exp_old["pred_ridge_sensorimotor_30d"].to_numpy(float), False),
    "Widened_Ridge_640D": ("Ridge, spectral (640)", tab_p["ridge_spectral"].to_numpy(float), False),
    "Random_Forest_640D": ("Random forest, spectral (640)", tab_p["rf_spectral"].to_numpy(float), False),
    "Widened_SVR_640D": ("RBF-SVR, spectral (640, frozen)", exp_old["pred_svr_spectral_widened_640d"].to_numpy(float), False),
    "Legacy_Ridge_640D": ("Legacy ridge, alpha=100 (640)", oof_old["pred_ridge_spectral"].to_numpy(float), False),
    "Mean_Baseline": ("LOSO mean baseline", mean_p, True),
}

df_ci, boot_store, boot_idx = boot_ci(y_p, primary_models, n_boot=10000, seed=0)
df_ci.to_csv("rerun_model_bootstrap_ci.csv", index=False)

# Paired comparisons (10,000 resamples, seed 0)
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
for a_k, b_k in pairs:
    pt_a, ba = boot_store[a_k]
    pt_b, bb = boot_store[b_k]
    row = {"Model_A": a_k, "Model_B": b_k}
    for m in ["R2", "MAE", "RMSE"]:
        row[f"d{m}_point"] = pt_a[m] - pt_b[m]
        diffs = [ba[i][m] - bb[i][m] for i in range(len(ba))]
        row[f"d{m}_ci_lo"] = float(np.percentile(diffs, 2.5))
        row[f"d{m}_ci_hi"] = float(np.percentile(diffs, 97.5))
    paired_rows.append(row)
df_paired = pd.DataFrame(paired_rows)
df_paired.to_csv("rerun_paired_comparisons.csv", index=False)

# Matched N=107 artifact sensitivity comparison (10,000 resamples, seed 0)
sc_subs = tab_sc["subject_id"].tolist()
mask_107 = tab_p["subject_id"].isin(sc_subs).values
y_107 = y_p[mask_107]
assert np.allclose(y_107, y_sc)

matched_pairs = [
    ("Ridge PSD+wPLI (2656)", tab_p["ridge_combined"].to_numpy(float)[mask_107], tab_sc["ridge_combined"].to_numpy(float)),
    ("Ridge wPLI (2016)", tab_p["ridge_wpli"].to_numpy(float)[mask_107], tab_sc["ridge_wpli"].to_numpy(float)),
    ("Ridge (640)", tab_p["ridge_spectral"].to_numpy(float)[mask_107], tab_sc["ridge_spectral"].to_numpy(float)),
    ("Random Forest (640)", tab_p["rf_spectral"].to_numpy(float)[mask_107], tab_sc["rf_spectral"].to_numpy(float)),
    ("Primary GCN (seed 42)", gcn_p["gcn_seed_42"].to_numpy(float)[mask_107], gcn_sc["gcn_seed_42"].to_numpy(float)),
    ("Hybrid Ensemble (seed 42)", hyb_p[mask_107], hyb_sc),
]
rng_m = np.random.default_rng(0)
idx_107 = rng_m.integers(0, len(y_107), size=(10000, len(y_107)))
matched_rows = []
for name, p_un, p_sc in matched_pairs:
    m_un = calc_metrics(y_107, p_un)
    m_sc = calc_metrics(y_107, p_sc)
    row = {
        "Model": name,
        "R2_unscr": m_un["R2"], "R2_scr": m_sc["R2"], "dR2_point": m_sc["R2"] - m_un["R2"],
        "r_unscr": m_un["r"], "r_scr": m_sc["r"], "dr_point": m_sc["r"] - m_un["r"],
        "MAE_unscr": m_un["MAE"], "MAE_scr": m_sc["MAE"], "dMAE_point": m_sc["MAE"] - m_un["MAE"],
        "RMSE_unscr": m_un["RMSE"], "RMSE_scr": m_sc["RMSE"], "dRMSE_point": m_sc["RMSE"] - m_un["RMSE"],
    }
    b_un = [calc_metrics(y_107[b], p_un[b]) for b in idx_107]
    b_sc = [calc_metrics(y_107[b], p_sc[b]) for b in idx_107]
    for m in ["R2", "r", "MAE", "RMSE"]:
        diffs = [b_sc[i][m] - b_un[i][m] for i in range(10000)]
        row[f"d{m}_ci_lo"] = float(np.percentile(diffs, 2.5))
        row[f"d{m}_ci_hi"] = float(np.percentile(diffs, 97.5))
    matched_rows.append(row)
df_matched = pd.DataFrame(matched_rows)
df_matched.to_csv("rerun_matched_artifact_sensitivity.csv", index=False)

# Quartile analysis (10,000 resamples, seed 0)
q_edges = np.quantile(y_p, [0.0, 0.25, 0.50, 0.75, 1.0])
q_idx = np.digitize(y_p, q_edges[1:-1], right=False)
p_comb = tab_p["ridge_combined"].to_numpy(float)
p_gcn42 = gcn_p["gcn_seed_42"].to_numpy(float)
q_rows = []
for q in range(4):
    m_q = q_idx == q
    yt_q = y_p[m_q] * 100.0
    pc_q = p_comb[m_q] * 100.0
    ph_q = hyb_p[m_q] * 100.0
    pg_q = p_gcn42[m_q] * 100.0
    pm_q = mean_p[m_q] * 100.0
    rng_q = np.random.default_rng(0)
    iq = rng_q.integers(0, len(yt_q), size=(10000, len(yt_q)))
    hyb_maes = [np.mean(np.abs(ph_q[b] - yt_q[b])) for b in iq]
    mean_maes = [np.mean(np.abs(pm_q[b] - yt_q[b])) for b in iq]
    diff_maes = [hyb_maes[i] - mean_maes[i] for i in range(10000)]
    q_rows.append({
        "Quartile": f"Q{q+1}",
        "n": int(m_q.sum()),
        "obs_min": float(yt_q.min()),
        "obs_max": float(yt_q.max()),
        "psd_wpli_ridge_mae": float(np.mean(np.abs(pc_q - yt_q))),
        "psd_wpli_ridge_bias": float(np.mean(pc_q - yt_q)),
        "hybrid_mae": float(np.mean(np.abs(ph_q - yt_q))),
        "hybrid_mae_ci_lo": float(np.percentile(hyb_maes, 2.5)),
        "hybrid_mae_ci_hi": float(np.percentile(hyb_maes, 97.5)),
        "hybrid_bias": float(np.mean(ph_q - yt_q)),
        "gcn_mae": float(np.mean(np.abs(pg_q - yt_q))),
        "gcn_bias": float(np.mean(pg_q - yt_q)),
        "mean_mae": float(np.mean(np.abs(pm_q - yt_q))),
        "mean_mae_ci_lo": float(np.percentile(mean_maes, 2.5)),
        "mean_mae_ci_hi": float(np.percentile(mean_maes, 97.5)),
        "mean_bias": float(np.mean(pm_q - yt_q)),
        "hybrid_minus_mean_mae": float(np.mean(np.abs(ph_q - yt_q)) - np.mean(np.abs(pm_q - yt_q))),
        "hybrid_minus_mean_ci_lo": float(np.percentile(diff_maes, 2.5)),
        "hybrid_minus_mean_ci_hi": float(np.percentile(diff_maes, 97.5)),
    })
df_q = pd.DataFrame(q_rows)
df_q.to_csv("rerun_quartile_analysis.csv", index=False)

# Calibration summary
cal_rows = []
for name, yp in [
    ("Ridge, PSD+wPLI", p_comb),
    ("Ridge, wPLI", tab_p["ridge_wpli"].to_numpy(float)),
    ("Hybrid", hyb_p),
    ("Primary GCN", p_gcn42),
]:
    yt_pct = y_p * 100.0
    yp_pct = yp * 100.0
    slope, intercept = np.polyfit(yt_pct, yp_pct, 1)
    ae = np.abs(yp_pct - yt_pct)
    cal_rows.append({
        "Model": name,
        "Slope": float(slope),
        "Intercept": float(intercept),
        "Bias": float(np.mean(yp_pct - yt_pct)),
        "SD_pred": float(np.std(yp_pct, ddof=1)),
        "Pct_le_5pp": float(np.mean(ae <= 5.0) * 100.0),
        "Pct_gt_15pp": float(np.mean(ae > 15.0) * 100.0),
    })
df_cal = pd.DataFrame(cal_rows)
df_cal.to_csv("rerun_calibration_summary.csv", index=False)

# Run-grouped summary (1000 resamples, seed 0)
rg_models = {
    "Ridge PSD+wPLI (2656)": ("Ridge PSD+wPLI (2656)", tab_rg["ridge_combined"].to_numpy(float), False),
    "Ridge wPLI (2016)": ("Ridge wPLI (2016)", tab_rg["ridge_wpli"].to_numpy(float), False),
    "Ridge (640)": ("Ridge (640)", tab_rg["ridge_spectral"].to_numpy(float), False),
    "Random Forest (640)": ("Random Forest (640)", tab_rg["rf_spectral"].to_numpy(float), False),
    "Primary GCN (seed 42)": ("Primary GCN (seed 42)", gcn_rg["gcn_seed_42"].to_numpy(float), False),
    "Hybrid (seed 42)": ("Hybrid (seed 42)", hyb_rg, False),
    "LOSO mean baseline": ("LOSO mean baseline", mean_rg, True),
}
df_rg_ci, _, _ = boot_ci(y_rg, rg_models, n_boot=1000, seed=0)
df_rg_ci.to_csv("rerun_rungroup_summary.csv", index=False)

# Ablation summary (1000 resamples, seed 0)
abl_models = {
    "Primary_GCN_seed42": ("Primary GCN, seed 42 (reference)", gcn_p["gcn_seed_42"].to_numpy(float), False),
    "GCN_self_loops": ("GCN, self-loops only", abl["gcn_self_loops_seed42"].to_numpy(float), False),
    "GCN_permuted": ("GCN, node-permuted adjacency", abl["gcn_permuted_seed42"].to_numpy(float), False),
    "Node_MLP": ("MLP on node features (frozen)", abl_old["mlp_no_graph"].to_numpy(float), False),
    "RF_wPLI": ("Random forest, wPLI (frozen)", abl_old["rf_wpli"].to_numpy(float), False),
    "Ridge_wPLI": ("Ridge, wPLI (2016)", tab_p["ridge_wpli"].to_numpy(float), False),
}
df_abl_ci, abl_boot, _ = boot_ci(y_p, abl_models, n_boot=1000, seed=0)
pt_ref, b_ref = abl_boot["Primary_GCN_seed42"]
d_r2_lo, d_r2_hi, d_mae_lo, d_mae_hi, d_r2_pt, d_mae_pt = [], [], [], [], [], []
for k in df_abl_ci["Model_Key"]:
    if k == "Primary_GCN_seed42":
        d_r2_pt.append(np.nan); d_r2_lo.append(np.nan); d_r2_hi.append(np.nan)
        d_mae_pt.append(np.nan); d_mae_lo.append(np.nan); d_mae_hi.append(np.nan)
    else:
        pt_k, b_k = abl_boot[k]
        dr2 = [b_k[i]["R2"] - b_ref[i]["R2"] for i in range(1000)]
        dmae = [b_k[i]["MAE"] - b_ref[i]["MAE"] for i in range(1000)]
        d_r2_pt.append(pt_k["R2"] - pt_ref["R2"]); d_r2_lo.append(float(np.percentile(dr2, 2.5))); d_r2_hi.append(float(np.percentile(dr2, 97.5)))
        d_mae_pt.append(pt_k["MAE"] - pt_ref["MAE"]); d_mae_lo.append(float(np.percentile(dmae, 2.5))); d_mae_hi.append(float(np.percentile(dmae, 97.5)))
df_abl_ci["dR2_vs_ref"] = d_r2_pt; df_abl_ci["dR2_ci_lo"] = d_r2_lo; df_abl_ci["dR2_ci_hi"] = d_r2_hi
df_abl_ci["dMAE_vs_ref"] = d_mae_pt; df_abl_ci["dMAE_ci_lo"] = d_mae_lo; df_abl_ci["dMAE_ci_hi"] = d_mae_hi
df_abl_ci.to_csv("rerun_ablation_summary.csv", index=False)

# ---------------------------------------------------------------------------
# Regenerate Figures 4-9 from new predictions
# ---------------------------------------------------------------------------
y_pct = y_p * 100.0
pc_pct = p_comb * 100.0
pw_pct = tab_p["ridge_wpli"].to_numpy(float) * 100.0
ph_pct = hyb_p * 100.0
pg_pct = p_gcn42 * 100.0
pm_pct = mean_p * 100.0

# Figure 4: Predicted vs Observed
fig, axes = plt.subplots(2, 2, figsize=(10.5, 9.2))
for ax, (title, pred, col) in zip(axes.flat, [
    ("Ridge, PSD + wPLI (2,656-D)", pc_pct, "#0b3c5d"),
    ("Ridge, Vectorized wPLI (2,016-D)", pw_pct, "#2b6cb0"),
    ("Hybrid Ensemble (GCN + RF, seed 42)", ph_pct, "#2e6f40"),
    ("Primary GCN (seed 42)", pg_pct, "#9c4221"),
]):
    r = np.corrcoef(y_pct, pred)[0, 1]
    r2 = 1.0 - np.sum((y_pct - pred) ** 2) / np.sum((y_pct - y_pct.mean()) ** 2)
    mae = np.mean(np.abs(y_pct - pred))
    slope, intercept = np.polyfit(y_pct, pred, 1)
    ax.scatter(y_pct, pred, alpha=0.75, color=col, edgecolor="white", s=38)
    xs = np.linspace(30, 100, 100)
    ax.plot(xs, xs, "--", color="#555555", lw=1.0, label="Identity (y = x)")
    ax.plot(xs, slope * xs + intercept, color="#c53030", lw=1.8, label=f"Fit: {slope:.2f}x + {intercept:.1f}")
    ax.set_title(f"{title}\nr = {r:.4f}, R² = {r2:+.4f}, MAE = {mae:.2f} pp")
    ax.set_xlabel("Observed Composite MI Accuracy (%)")
    ax.set_ylabel("Predicted Composite MI Accuracy (%)")
    ax.set_xlim(30, 102); ax.set_ylim(30, 102)
    ax.legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig(FIG_DIR / "figure4_predicted_vs_observed_scatter.png"); plt.close(fig)

# Figure 5: Model comparison LOSO
order_keys = [
    "Ridge_PSD_wPLI_2656D", "Ridge_wPLI_2016D", "Primary_GCN_seed42",
    "Hybrid_Ensemble_seed42", "GCN_Ensemble_seed42", "Refined_ResGCN_seed42",
    "Ridge_Sensorimotor_30D", "Widened_Ridge_640D", "Random_Forest_640D",
    "Widened_SVR_640D", "Mean_Baseline",
]
sub_ci = df_ci.set_index("Model_Key").loc[order_keys]
fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.5))
y_pos = np.arange(len(order_keys))[::-1]
names_short = [
    "Ridge PSD+wPLI (2,656-D)", "Ridge wPLI (2,016-D)", "Primary GCN (s42)",
    "Hybrid Ensemble (s42)", "GCN Ensemble (frozen)", "Refined ResGCN (frozen)",
    "Ridge Sensorimotor (30-D)", "Widened Ridge (640-D)", "Random Forest (640-D)",
    "Widened SVR (640-D)", "Mean Baseline (r=NA)",
]
r2_pts = sub_ci["R2_point"].values
r2_lo = np.maximum(0.0, r2_pts - sub_ci["R2_ci_lo"].values)
r2_hi = np.maximum(0.0, sub_ci["R2_ci_hi"].values - r2_pts)
mae_pts = sub_ci["MAE_point"].values
mae_lo = np.maximum(0.0, mae_pts - sub_ci["MAE_ci_lo"].values)
mae_hi = np.maximum(0.0, sub_ci["MAE_ci_hi"].values - mae_pts)
cols_bar = ["#0b3c5d", "#2b6cb0", "#9c4221", "#2e6f40", "#38a169", "#dd6b20", "#4a5568", "#718096", "#805ad5", "#b7791f", "#a0aec0"]
axes[0].barh(y_pos, r2_pts, xerr=[r2_lo, r2_hi], color=cols_bar, capsize=3, height=0.65)
axes[0].axvline(0.0, color="#333333", lw=1.0, ls="--")
axes[0].set_yticks(y_pos); axes[0].set_yticklabels(names_short)
axes[0].set_xlabel("Out-of-Fold R² (95% Bootstrap CI, B = 10,000)")
axes[0].set_title("A. Variance Explained (R²)")
axes[1].barh(y_pos, mae_pts, xerr=[mae_lo, mae_hi], color=cols_bar, capsize=3, height=0.65)
axes[1].set_yticks(y_pos); axes[1].set_yticklabels([""] * len(names_short))
axes[1].set_xlabel("Out-of-Fold MAE in pp (95% Bootstrap CI)")
axes[1].set_title("B. Mean Absolute Error (pp)")
axes[1].set_xlim(6, 15.5)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure5_model_comparison_loso.png"); plt.close(fig)

# Figure 6: Residual diagnostics (using RMSE/SD accurately)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
res_c = pc_pct - y_pct
res_h = ph_pct - y_pct
axes[0].hist(res_c, bins=18, alpha=0.6, color="#0b3c5d", label=f"Ridge PSD+wPLI (RMSE={np.sqrt(np.mean(res_c**2)):.2f} pp)")
axes[0].hist(res_h, bins=18, alpha=0.5, color="#2e6f40", label=f"Hybrid (RMSE={np.sqrt(np.mean(res_h**2)):.2f} pp)")
axes[0].axvline(0, color="#c53030", ls="--", lw=1.2)
axes[0].set_xlabel("Prediction Error (Predicted - Observed, pp)")
axes[0].set_ylabel("Subject Count")
axes[0].set_title("A. Residual Histogram (N = 109)")
axes[0].legend(frameon=False)
axes[1].scatter(y_pct, res_c, alpha=0.75, color="#0b3c5d", label="Ridge PSD+wPLI", s=34)
axes[1].scatter(y_pct, res_h, alpha=0.55, color="#2e6f40", label="Hybrid Ensemble", s=34, marker="^")
axes[1].axhline(0, color="#c53030", ls="--", lw=1.2)
axes[1].set_xlabel("Observed Composite MI Accuracy (%)")
axes[1].set_ylabel("Residual (Predicted - Observed, pp)")
axes[1].set_title("B. Regression-to-the-Mean Bias Across Target Range")
axes[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure6_residual_distribution_diagnostics.png"); plt.close(fig)

# Figure 7: Quartiles
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6))
x_q = np.arange(4); w = 0.25
axes[0].bar(x_q - w, df_q["psd_wpli_ridge_mae"], width=w, label="Ridge PSD+wPLI", color="#0b3c5d")
axes[0].bar(x_q, df_q["hybrid_mae"], width=w, label="Hybrid Ensemble", color="#2e6f40")
axes[0].bar(x_q + w, df_q["mean_mae"], width=w, label="Mean Baseline", color="#a0aec0")
for i in range(4):
    axes[0].text(x_q[i], df_q["hybrid_mae"].iloc[i] + 0.3, f"{df_q['hybrid_mae'].iloc[i]:.2f}", ha="center", va="bottom", fontsize=7.5)
    axes[0].text(x_q[i] + w, df_q["mean_mae"].iloc[i] + 0.3, f"{df_q['mean_mae'].iloc[i]:.2f}", ha="center", va="bottom", fontsize=7.5)
axes[0].set_xticks(x_q); axes[0].set_xticklabels([f"Q{i+1}\n({df_q['obs_min'].iloc[i]:.0f}-{df_q['obs_max'].iloc[i]:.0f}%)" for i in range(4)])
axes[0].set_ylabel("Mean Absolute Error (pp)")
axes[0].set_title("A. MAE by Observed Quartile")
axes[0].legend(frameon=False)
axes[1].bar(x_q - w, df_q["psd_wpli_ridge_bias"], width=w, label="Ridge PSD+wPLI", color="#0b3c5d")
axes[1].bar(x_q, df_q["hybrid_bias"], width=w, label="Hybrid Ensemble", color="#2e6f40")
axes[1].bar(x_q + w, df_q["mean_bias"], width=w, label="Mean Baseline", color="#a0aec0")
for i in range(4):
    v = df_q["hybrid_bias"].iloc[i]
    axes[1].text(x_q[i], v + (0.6 if v >= 0 else -1.5), f"{v:+.1f}", ha="center", va="bottom", fontsize=7.5)
axes[1].axhline(0, color="#333333", lw=1.0)
axes[1].set_xticks(x_q); axes[1].set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
axes[1].set_ylabel("Mean Bias (Predicted - Observed, pp)")
axes[1].set_title("B. Quartile Bias (Compression Toward Cohort Mean)")
axes[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure7_calibration_and_error_by_quartile.png"); plt.close(fig)

# Figure 8: Graph ablation
gcn_5_r2 = float(np.mean([calc_metrics(y_p, gcn_p[f"gcn_seed_{s}"].to_numpy(float))["R2"] for s in [42, 100, 2024, 777, 999]]))
abl_map = df_abl_ci.set_index("Model_Key")["R2_point"].to_dict()
labels_abl = ["Ridge PSD+wPLI\n(2,656-D)", "Ridge wPLI\n(2,016-D)", "Primary GCN\n(seed 42)", "RF wPLI\n(frozen)", "GCN Identity\nAdj.", "GCN Permuted\nAdj.", "GCN 5-Seed\nMean", "Node MLP\n(frozen)"]
r2_abl = [
    float(df_ci.set_index("Model_Key").loc["Ridge_PSD_wPLI_2656D", "R2_point"]),
    abl_map["Ridge_wPLI"],
    abl_map["Primary_GCN_seed42"],
    abl_map["RF_wPLI"],
    abl_map["GCN_self_loops"],
    abl_map["GCN_permuted"],
    gcn_5_r2,
    abl_map["Node_MLP"],
]
cols_abl = ["#0b3c5d", "#2b6cb0", "#9c4221", "#4c51bf", "#718096", "#a0aec0", "#dd6b20", "#c53030"]
fig, ax = plt.subplots(figsize=(10.5, 4.6))
bars = ax.bar(labels_abl, r2_abl, color=cols_abl, width=0.58)
ax.axhline(0, color="#333333", lw=1.0)
for bar, v in zip(bars, r2_abl):
    ax.text(bar.get_x() + bar.get_width() / 2, v + (0.015 if v >= 0 else -0.035), f"{v:+.4f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax.set_ylabel("Out-of-Fold R² (109-Subject LOSO)")
ax.set_title("Graph Topology Ablation vs. Vectorized Connectivity Models")
ax.set_ylim(-0.32, 0.42); ax.tick_params(axis="x", rotation=15)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure8_graph_ablation_negative_controls.png"); plt.close(fig)

# Figure 9: Absolute error distribution
fig, ax = plt.subplots(figsize=(9.5, 4.6))
bins = [0, 5, 10, 15, 100]; band_labels = ["<= 5 pp", "5 - 10 pp", "10 - 15 pp", "> 15 pp"]
c_comb = np.histogram(np.abs(y_pct - pc_pct), bins=bins)[0] / 109.0 * 100
c_hyb = np.histogram(np.abs(y_pct - ph_pct), bins=bins)[0] / 109.0 * 100
c_mean = np.histogram(np.abs(y_pct - pm_pct), bins=bins)[0] / 109.0 * 100
xb = np.arange(4); wb = 0.25
ax.bar(xb - wb, c_comb, width=wb, label="Ridge PSD+wPLI (2,656-D)", color="#0b3c5d")
ax.bar(xb, c_hyb, width=wb, label="Hybrid Ensemble (seed 42)", color="#2e6f40")
ax.bar(xb + wb, c_mean, width=wb, label="Mean Baseline (LOSO)", color="#a0aec0")
for i in range(4):
    ax.text(xb[i] - wb, c_comb[i] + 0.6, f"{c_comb[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
    ax.text(xb[i], c_hyb[i] + 0.6, f"{c_hyb[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
    ax.text(xb[i] + wb, c_mean[i] + 0.6, f"{c_mean[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
ax.set_xticks(xb); ax.set_xticklabels(band_labels)
ax.set_ylabel("Percentage of Subjects (%, N = 109)")
ax.set_title("Subject-Level Absolute Prediction Error Distribution")
ax.set_ylim(0, 42); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure9_absolute_error_distribution.png"); plt.close(fig)

print("Completed stats, tables, and Figures 4-9 regeneration.")
