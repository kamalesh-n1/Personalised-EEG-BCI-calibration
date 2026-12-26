import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import scipy.stats as stats

REPO_ROOT = Path(__file__).resolve().parents[2]
PREV_DIR = REPO_ROOT / "outputs" / "final_ieee_audit_2026"
OUT_DIR = Path(__file__).resolve().parent
LOG_DIR = OUT_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

B_BOOT = 10000
BOOT_SEED = 0

def calc_metrics(yt, yp, is_mean_baseline=False):
    err = yt - yp
    r2 = 1.0 - np.sum(err ** 2) / np.sum((yt - yt.mean()) ** 2)
    mae = 100.0 * np.mean(np.abs(err))
    rmse = 100.0 * np.sqrt(np.mean(err ** 2))
    if is_mean_baseline or np.std(yp) == 0:
        return dict(r=np.nan, p=np.nan, rho=np.nan, rho_p=np.nan, R2=float(r2), MAE=float(mae), RMSE=float(rmse))
    r, p = stats.pearsonr(yt, yp)
    rho, rho_p = stats.spearmanr(yt, yp)
    return dict(r=float(r), p=float(p), rho=float(rho), rho_p=float(rho_p), R2=float(r2), MAE=float(mae), RMSE=float(rmse))

# ---------------------------------------------------------------------------
# 1. MATCHED-SUBJECT ARTIFACT SENSITIVITY (N=109 vs N=107 Matched vs Screened)
# ---------------------------------------------------------------------------
oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv")
abl = pd.read_csv(REPO_ROOT / "outputs" / "revision_2026_10" / "ablation_oof_predictions.csv")
scr = pd.read_csv(PREV_DIR / "artifact_cleaned_abs300_loso_predictions.csv")
ret = pd.read_csv(PREV_DIR / "artifact_retention_abs300_per_subject.csv")

all_subs = oof["subject_id"].tolist()
scr_subs = scr["subject_id"].tolist()
excluded_subs = sorted(list(set(all_subs) - set(scr_subs)))
print(f"Excluded subjects in abs_300uV: {excluded_subs}")

# Verify target identity on 107 matched subjects
oof_m = oof.set_index("subject_id").loc[scr_subs]
exp_m = exp.set_index("subject_id").loc[scr_subs]
scr_m = scr.set_index("subject_id").loc[scr_subs]
max_y_diff = np.max(np.abs(oof_m["actual_mi_accuracy"].values - scr_m["actual_mi_accuracy"].values))
assert max_y_diff < 1e-12, f"Target mismatch on matched 107 subjects: {max_y_diff}"
print(f"Verified identical target values on matched 107 subjects (max diff = {max_y_diff:.2e})")

# Excluded subjects report
excl_rows = []
for s in excluded_subs:
    r_ret = ret[ret["subject_id"] == s].iloc[0]
    r_oof = oof[oof["subject_id"] == s].iloc[0]
    r_exp = exp[exp["subject_id"] == s].iloc[0]
    excl_rows.append({
        "subject_id": s,
        "r01_total": int(r_ret["r01_total"]), "r01_kept": int(r_ret["r01_kept"]),
        "r02_total": int(r_ret["r02_total"]), "r02_kept": int(r_ret["r02_kept"]),
        "actual_mi_pct": float(100 * r_oof["actual_mi_accuracy"]),
        "orig_psd_wpli_ridge_err_pp": float(100 * (r_exp["pred_ridge_psd_wpli_2656d"] - r_oof["actual_mi_accuracy"])),
        "orig_primary_gcn_err_pp": float(100 * (r_oof["pred_base_gcn_alpha"] - r_oof["actual_mi_accuracy"])),
        "orig_hybrid_err_pp": float(100 * (r_oof["pred_gcn_rf_hybrid"] - r_oof["actual_mi_accuracy"])),
    })
pd.DataFrame(excl_rows).to_csv(OUT_DIR / "matched_artifact_excluded_subjects.csv", index=False)

y_109 = oof["actual_mi_accuracy"].to_numpy(float)
y_107 = scr_m["actual_mi_accuracy"].to_numpy(float)

matched_specs = [
    ("Ridge PSD+wPLI (2,656-D)", exp["pred_ridge_psd_wpli_2656d"].to_numpy(float), exp_m["pred_ridge_psd_wpli_2656d"].to_numpy(float), scr_m["pred_ridge_psd_wpli_2656d"].to_numpy(float)),
    ("Ridge wPLI (2,016-D)", exp["pred_ridge_wpli_2016d"].to_numpy(float), exp_m["pred_ridge_wpli_2016d"].to_numpy(float), scr_m["pred_ridge_wpli_2016d"].to_numpy(float)),
    ("Widened Ridge (640-D)", exp["pred_ridge_spectral_widened_640d"].to_numpy(float), exp_m["pred_ridge_spectral_widened_640d"].to_numpy(float), scr_m["pred_ridge_spectral_640d"].to_numpy(float)),
    ("Random Forest (640-D)", oof["pred_rf_spectral"].to_numpy(float), oof_m["pred_rf_spectral"].to_numpy(float), scr_m["pred_rf_spectral_640d"].to_numpy(float)),
    ("Primary GCN (seed 42)", oof["pred_base_gcn_alpha"].to_numpy(float), oof_m["pred_base_gcn_alpha"].to_numpy(float), scr_m["pred_primary_gcn_seed42"].to_numpy(float)),
    ("Hybrid Ensemble (seed 42)", oof["pred_gcn_rf_hybrid"].to_numpy(float), oof_m["pred_gcn_rf_hybrid"].to_numpy(float), scr_m["pred_hybrid_seed42"].to_numpy(float)),
]

rng107 = np.random.default_rng(BOOT_SEED)
idx107 = rng107.integers(0, len(y_107), size=(B_BOOT, len(y_107)))

matched_rows = []
for name, p109, p107_orig, p107_scr in matched_specs:
    m109 = calc_metrics(y_109, p109)
    m107_o = calc_metrics(y_107, p107_orig)
    m107_s = calc_metrics(y_107, p107_scr)

    b_o = [calc_metrics(y_107[ii], p107_orig[ii]) for ii in idx107]
    b_s = [calc_metrics(y_107[ii], p107_scr[ii]) for ii in idx107]

    dr2_pt = m107_s["R2"] - m107_o["R2"]
    dr2_ci = np.percentile([bs["R2"] - bo["R2"] for bs, bo in zip(b_s, b_o)], [2.5, 97.5])
    dr_pt = m107_s["r"] - m107_o["r"]
    dr_ci = np.percentile([bs["r"] - bo["r"] for bs, bo in zip(b_s, b_o)], [2.5, 97.5])
    dmae_pt = m107_s["MAE"] - m107_o["MAE"]
    dmae_ci = np.percentile([bs["MAE"] - bo["MAE"] for bs, bo in zip(b_s, b_o)], [2.5, 97.5])
    drmse_pt = m107_s["RMSE"] - m107_o["RMSE"]
    drmse_ci = np.percentile([bs["RMSE"] - bo["RMSE"] for bs, bo in zip(b_s, b_o)], [2.5, 97.5])

    matched_rows.append({
        "Model": name,
        "Orig_109_r": m109["r"], "Orig_109_R2": m109["R2"], "Orig_109_MAE": m109["MAE"], "Orig_109_RMSE": m109["RMSE"],
        "Matched_107_Orig_r": m107_o["r"], "Matched_107_Orig_rho": m107_o["rho"], "Matched_107_Orig_R2": m107_o["R2"], "Matched_107_Orig_MAE": m107_o["MAE"], "Matched_107_Orig_RMSE": m107_o["RMSE"],
        "Screened_107_r": m107_s["r"], "Screened_107_rho": m107_s["rho"], "Screened_107_R2": m107_s["R2"], "Screened_107_MAE": m107_s["MAE"], "Screened_107_RMSE": m107_s["RMSE"],
        "delta_R2_screened_minus_orig": dr2_pt, "delta_R2_ci_lo": float(dr2_ci[0]), "delta_R2_ci_hi": float(dr2_ci[1]),
        "delta_r_screened_minus_orig": dr_pt, "delta_r_ci_lo": float(dr_ci[0]), "delta_r_ci_hi": float(dr_ci[1]),
        "delta_MAE_screened_minus_orig": dmae_pt, "delta_MAE_ci_lo": float(dmae_ci[0]), "delta_MAE_ci_hi": float(dmae_ci[1]),
        "delta_RMSE_screened_minus_orig": drmse_pt, "delta_RMSE_ci_lo": float(drmse_ci[0]), "delta_RMSE_ci_hi": float(drmse_ci[1]),
    })
    print(f"Matched 107 | {name:25s}: Orig R2={m107_o['R2']:+.4f}, Scr R2={m107_s['R2']:+.4f}, dR2={dr2_pt:+.4f} [{dr2_ci[0]:+.4f}, {dr2_ci[1]:+.4f}], dMAE={dmae_pt:+.2f} [{dmae_ci[0]:+.2f}, {dmae_ci[1]:+.2f}]")

pd.DataFrame(matched_rows).to_csv(OUT_DIR / "FINAL_MATCHED_ARTIFACT_SENSITIVITY.csv", index=False)

# ---------------------------------------------------------------------------
# 2. REBUILD MAIN METRICS, BOOTSTRAP CI, PAIRED COMPARISONS (Mean Baseline r/rho = NA)
# ---------------------------------------------------------------------------
models = {
    "Ridge_PSD_wPLI_2656D": ("Ridge, PSD + wPLI (2,656-D)", exp["pred_ridge_psd_wpli_2656d"].to_numpy(float), False),
    "Ridge_wPLI_2016D": ("Ridge, Vectorized wPLI (2,016-D)", exp["pred_ridge_wpli_2016d"].to_numpy(float), False),
    "Hybrid_Ensemble_seed42": ("Hybrid Ensemble (GCN + RF, seed 42)", oof["pred_gcn_rf_hybrid"].to_numpy(float), False),
    "GCN_Ensemble_seed42": ("GCN Ensemble (seed 42)", oof["pred_gcn_ensemble"].to_numpy(float), False),
    "Primary_GCN_seed42": ("Primary GCN (seed 42)", oof["pred_base_gcn_alpha"].to_numpy(float), False),
    "Refined_ResGCN_seed42": ("Refined ResGCN (seed 42)", oof["pred_resgcn_dual_band"].to_numpy(float), False),
    "Ridge_Sensorimotor_30D": ("Ridge, Sensorimotor (30-D)", exp["pred_ridge_sensorimotor_30d"].to_numpy(float), False),
    "Widened_Ridge_640D": ("Widened Ridge, Spectral (640-D)", exp["pred_ridge_spectral_widened_640d"].to_numpy(float), False),
    "Random_Forest_640D": ("Random Forest, Spectral (640-D)", oof["pred_rf_spectral"].to_numpy(float), False),
    "Widened_SVR_640D": ("Widened SVR (RBF), Spectral (640-D)", exp["pred_svr_spectral_widened_640d"].to_numpy(float), False),
    "Legacy_Ridge_alpha100": ("Legacy Ridge (640-D, fixed alpha=100)", oof["pred_ridge_spectral"].to_numpy(float), False),
    "Mean_Baseline": ("Mean Baseline (LOSO)", (y_109.sum() - y_109) / (len(y_109) - 1), True),
}

rng109 = np.random.default_rng(BOOT_SEED)
idx109 = rng109.integers(0, len(y_109), size=(B_BOOT, len(y_109)))

boot_cache = {}
metrics_rows, ci_rows = [], []
for key, (label, p, is_mb) in models.items():
    pt = calc_metrics(y_109, p, is_mean_baseline=is_mb)
    metrics_rows.append({"Model_Key": key, "Model_Name": label, **pt})
    b_list = [calc_metrics(y_109[ii], p[ii], is_mean_baseline=is_mb) for ii in idx109]
    boot_cache[key] = b_list
    rec = {"Model_Key": key, "Model_Name": label}
    for m in ["r", "rho", "R2", "MAE", "RMSE"]:
        vals = [b[m] for b in b_list]
        if is_mb and m in ("r", "rho"):
            rec[f"{m}_point"] = np.nan
            rec[f"{m}_ci_lo"] = np.nan
            rec[f"{m}_ci_hi"] = np.nan
        else:
            lo, hi = np.percentile(vals, [2.5, 97.5])
            rec[f"{m}_point"] = pt[m]
            rec[f"{m}_ci_lo"] = float(lo)
            rec[f"{m}_ci_hi"] = float(hi)
    ci_rows.append(rec)

pd.DataFrame(metrics_rows).to_csv(OUT_DIR / "FINAL_MODEL_METRICS.csv", index=False, na_rep="NA")
pd.DataFrame(ci_rows).to_csv(OUT_DIR / "FINAL_MODEL_BOOTSTRAP_CI.csv", index=False, na_rep="NA")

# Paired Comparisons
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
    pt1 = calc_metrics(y_109, models[k1][1], models[k1][2])
    pt2 = calc_metrics(y_109, models[k2][1], models[k2][2])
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

# ---------------------------------------------------------------------------
# 3. QUARTILE ANALYSIS WITH BOOTSTRAP CIs (ISSUE 4)
# ---------------------------------------------------------------------------
q_edges = np.quantile(y_109, [0.0, 0.25, 0.5, 0.75, 1.0])
q_rows = []
for qi in range(4):
    lo, hi = q_edges[qi], q_edges[qi + 1]
    mask = (y_109 >= lo) & (y_109 <= hi if qi == 3 else y_109 < hi)
    y_q = y_109[mask]
    p_hyb_q = models["Hybrid_Ensemble_seed42"][1][mask]
    p_mean_q = models["Mean_Baseline"][1][mask]
    p_comb_q = models["Ridge_PSD_wPLI_2656D"][1][mask]
    p_gcn_q = models["Primary_GCN_seed42"][1][mask]

    # Bootstrap within quartile (B=10000, seed=0)
    rng_q = np.random.default_rng(BOOT_SEED)
    idx_q = rng_q.integers(0, len(y_q), size=(B_BOOT, len(y_q)))
    b_hyb_mae = [100 * np.mean(np.abs(y_q[ii] - p_hyb_q[ii])) for ii in idx_q]
    b_mean_mae = [100 * np.mean(np.abs(y_q[ii] - p_mean_q[ii])) for ii in idx_q]
    b_dmae = [h - m for h, m in zip(b_hyb_mae, b_mean_mae)]

    hyb_mae_pt = float(100 * np.mean(np.abs(y_q - p_hyb_q)))
    mean_mae_pt = float(100 * np.mean(np.abs(y_q - p_mean_q)))
    q_rows.append({
        "Quartile": f"Q{qi+1}",
        "N": int(mask.sum()),
        "True_Mean_Pct": float(100 * y_q.mean()),
        "True_Min_Pct": float(100 * y_q.min()),
        "True_Max_Pct": float(100 * y_q.max()),
        "hybrid_mae": hyb_mae_pt,
        "hybrid_mae_ci_lo": float(np.percentile(b_hyb_mae, 2.5)),
        "hybrid_mae_ci_hi": float(np.percentile(b_hyb_mae, 97.5)),
        "hybrid_bias": float(100 * np.mean(p_hyb_q - y_q)),
        "mean_mae": mean_mae_pt,
        "mean_mae_ci_lo": float(np.percentile(b_mean_mae, 2.5)),
        "mean_mae_ci_hi": float(np.percentile(b_mean_mae, 97.5)),
        "mean_bias": float(100 * np.mean(p_mean_q - y_q)),
        "delta_mae_hybrid_minus_mean": hyb_mae_pt - mean_mae_pt,
        "delta_mae_ci_lo": float(np.percentile(b_dmae, 2.5)),
        "delta_mae_ci_hi": float(np.percentile(b_dmae, 97.5)),
        "psd_wpli_ridge_mae": float(100 * np.mean(np.abs(y_q - p_comb_q))),
        "psd_wpli_ridge_bias": float(100 * np.mean(p_comb_q - y_q)),
        "gcn_mae": float(100 * np.mean(np.abs(y_q - p_gcn_q))),
        "gcn_bias": float(100 * np.mean(p_gcn_q - y_q)),
    })
pd.DataFrame(q_rows).to_csv(OUT_DIR / "FINAL_QUARTILE_ANALYSIS.csv", index=False)

# ---------------------------------------------------------------------------
# 4. UPDATE RUN-GROUPED (Mean Baseline = NA) & CLASSIFIED PERMUTATIONS (ISSUE 6)
# ---------------------------------------------------------------------------
df_rg_tbl = pd.read_csv(PREV_DIR / "FINAL_RUN_GROUPED_TARGET.csv")
mb_mask = df_rg_tbl["Model"] == "Mean Baseline"
df_rg_tbl.loc[mb_mask, ["r", "r_ci_lo", "r_ci_hi", "p_value", "rho"]] = np.nan
df_rg_tbl.to_csv(OUT_DIR / "FINAL_RUN_GROUPED_TARGET.csv", index=False, na_rep="NA")

df_perm_prev = pd.read_csv(PREV_DIR / "FINAL_PERMUTATION_TESTS.csv")
perm_rows = []
for _, r in df_perm_prev.iterrows():
    tt = r["Test_Type"]
    if "Fixed-Prediction" in tt:
        tclass = "A_Fixed_Prediction"
        frozen, refit, hpo, prep, fs = True, False, False, False, False
        h0 = "No association between frozen OOF predictions and permuted subject targets"
    else:
        tclass = "B_Model_Refit"
        frozen, refit, hpo, prep, fs = False, True, True, False, False
        h0 = "Model trained on permuted targets yields no better R2 than observed"
    perm_rows.append({
        "Model": r["Model"],
        "Test_Class": tclass,
        "Test_Type": tt,
        "N_perm": int(r["N_perm"]),
        "Predictions_Frozen": frozen,
        "Model_Refitted": refit,
        "HPO_Repeated": hpo,
        "Preprocessing_Repeated": prep,
        "Feature_Selection_Repeated": fs,
        "Null_Hypothesis": h0,
        "Obs_R2": float(r["Obs_R2"]),
        "Obs_r": float(r["Obs_r"]),
        "Null_R2_Mean": float(r["Null_R2_Mean"]),
        "Null_R2_q95": float(r["Null_R2_q95"]),
        "N_exceedances": int(r["N_exceedances"]),
        "Corrected_Empirical_p": float((int(r["N_exceedances"]) + 1) / (int(r["N_perm"]) + 1)),
    })
pd.DataFrame(perm_rows).to_csv(OUT_DIR / "FINAL_PERMUTATION_TESTS.csv", index=False)

# Copy unchanged authoritative tables
for fn in ["FINAL_SEED_STABILITY.csv", "FINAL_ARTIFACT_SENSITIVITY.csv"]:
    pd.read_csv(PREV_DIR / fn).to_csv(OUT_DIR / fn, index=False)

print("All corrected statistical CSVs saved to", OUT_DIR)
