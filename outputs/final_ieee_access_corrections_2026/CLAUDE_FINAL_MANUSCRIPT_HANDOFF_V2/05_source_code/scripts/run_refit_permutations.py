import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
FEAT_DIR = REPO_ROOT / "outputs" / "features"
CONN_DIR = REPO_ROOT / "outputs" / "connectivity"

oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
y = oof["actual_mi_accuracy"].to_numpy(float)
sub_ids = oof["subject_id"].tolist()

with open(REPO_ROOT / "outputs" / "benchmark" / "loso_splits.json") as fp:
    splits = json.load(fp)

rel_cols = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]
Xnode_list, adj_list = [], []
for sub in sub_ids:
    sl = sub.lower()
    eo = pd.read_csv(FEAT_DIR / f"stage6_{sl}" / f"{sub}_R01_band_powers.csv", index_col=0)[rel_cols].values
    ec = pd.read_csv(FEAT_DIR / f"stage6_{sl}" / f"{sub}_R02_band_powers.csv", index_col=0)[rel_cols].values
    Xnode_list.append(np.hstack([eo, ec]))
    a1 = np.load(CONN_DIR / f"stage7_{sl}" / f"{sub}_R01_alpha_wpli.npy")
    a2 = np.load(CONN_DIR / f"stage7_{sl}" / f"{sub}_R02_alpha_wpli.npy")
    adj_list.append(0.5 * (a1 + a2))

X640 = np.array([x.flatten() for x in Xnode_list])
triu_idx = np.triu_indices(64, k=1)
Xwpli = np.array([a[triu_idx] for a in adj_list])
Xcomb = np.hstack([X640, Xwpli])

def precompute_dual_ridge_operators(X_mat, alphas=(100.0, 1000.0, 10000.0)):
    """Precompute exact dual Ridge hat/prediction operators for each outer LOSO fold."""
    ops = []
    for sp in splits:
        tr, te = sp["train_idx"], sp["test_idx"]
        sc = StandardScaler()
        Xtr = sc.fit_transform(X_mat[tr])
        Xte = sc.transform(X_mat[te])
        K_tr = Xtr @ Xtr.T  # (108, 108)
        K_te = Xte @ Xtr.T  # (1, 108)
        eigvals, eigvecs = np.linalg.eigh(K_tr)
        # For centered y_tr: intercept = mean(y_tr), coef_dual = V diag(1/(lam+alpha)) V^T (y_tr - mean)
        fold_ops = []
        for a in alphas:
            inv_K = (eigvecs / (eigvals + a)) @ eigvecs.T
            # LOOCV hat diagonal for GCV/LOOCV alpha selection
            H_diag = np.sum(K_tr * inv_K, axis=1)
            pred_vec = (K_te @ inv_K).ravel()  # (108,)
            fold_ops.append((a, inv_K, H_diag, pred_vec))
        ops.append((tr, te[0], fold_ops))
    return ops

def fast_loso_ridge_batch(ops, Y_perm):
    """Y_perm: (B, 109). Returns r_arr (B,), r2_arr (B,)."""
    B = Y_perm.shape[0]
    preds = np.zeros((B, 109), dtype=np.float64)
    for tr, te_idx, fold_ops in ops:
        Y_tr = Y_perm[:, tr]  # (B, 108)
        y_mean = Y_tr.mean(axis=1, keepdims=True)
        Y_c = Y_tr - y_mean
        best_err = np.full(B, np.inf)
        best_pred = np.zeros(B)
        for a, inv_K, H_diag, pred_vec in fold_ops:
            # Exact LOOCV residual for Ridge: (I - H) y_c / (1 - H_ii)
            # Note: K_tr @ inv_K @ y_c = y_c - a * inv_K @ y_c
            res = (a * (Y_c @ inv_K)) / (1.0 - H_diag)[None, :]
            loo_mse = np.mean(res ** 2, axis=1)
            p_te = y_mean.ravel() + (Y_c @ pred_vec)
            better = loo_mse < best_err
            best_err[better] = loo_mse[better]
            best_pred[better] = p_te[better]
        preds[:, te_idx] = best_pred
    # Vectorized r2 and r
    err = Y_perm - preds
    ss_res = np.sum(err ** 2, axis=1)
    ss_tot = np.sum((Y_perm - Y_perm.mean(axis=1, keepdims=True)) ** 2, axis=1)
    r2_arr = 1.0 - ss_res / ss_tot
    return r2_arr

B_REFIT = 1000
rng = np.random.default_rng(42)
Y_perm = np.array([rng.permutation(y) for _ in range(B_REFIT)])

rows = []
old_perm = json.loads((REPO_ROOT / "outputs" / "revision_2026_10" / "permutation_test_summary.json").read_text())
for k, v in old_perm.get("fixed_chance_reference", {}).items():
    rows.append({
        "Model": k,
        "Test_Type": "Fixed-Prediction Target Permutation (no model refit)",
        "N_perm": v["n_perm"],
        "Obs_R2": v["obs_r2"],
        "Obs_r": v["obs_r"],
        "Null_R2_Mean": v["null_r2_mean"],
        "Null_R2_q95": v["null_r2_q95"],
        "N_exceedances": v["n_greater_equal"],
        "Empirical_p": (v["n_greater_equal"] + 1) / (v["n_perm"] + 1),
    })
for k, v in old_perm.get("refit_permutation", {}).items():
    rows.append({
        "Model": k,
        "Test_Type": "Full LOSO Refit Permutation (archived)",
        "N_perm": v["n_perm"],
        "Obs_R2": v["obs_r2"],
        "Obs_r": v["obs_r"],
        "Null_R2_Mean": v["null_r2_mean"],
        "Null_R2_q95": v["null_r2_q95"],
        "N_exceedances": v["n_greater_equal"],
        "Empirical_p": (v["n_greater_equal"] + 1) / (v["n_perm"] + 1),
    })

exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv")
for name, Xm, col in [
    ("Ridge_PSD_wPLI_2656D", Xcomb, "pred_ridge_psd_wpli_2656d"),
    ("Ridge_wPLI_2016D", Xwpli, "pred_ridge_wpli_2016d"),
    ("Widened_Ridge_640D", X640, "pred_ridge_spectral_widened_640d"),
]:
    p_obs = exp[col].to_numpy(float)
    obs_r = float(np.corrcoef(y, p_obs)[0, 1])
    obs_r2 = float(1.0 - np.sum((y - p_obs)**2) / np.sum((y - y.mean())**2))
    ops = precompute_dual_ridge_operators(Xm, alphas=(100.0, 1000.0, 10000.0, 100000.0))
    null_r2s = fast_loso_ridge_batch(ops, Y_perm)
    b_exc = int(np.sum(null_r2s >= obs_r2))
    emp_p = float((b_exc + 1) / (B_REFIT + 1))
    rows.append({
        "Model": name,
        "Test_Type": "Full LOSO Refit Permutation (Exact Dual Ridge LOOCV, B=1000)",
        "N_perm": B_REFIT,
        "Obs_R2": obs_r2,
        "Obs_r": obs_r,
        "Null_R2_Mean": float(null_r2s.mean()),
        "Null_R2_q95": float(np.percentile(null_r2s, 95)),
        "N_exceedances": b_exc,
        "Empirical_p": emp_p,
    })
    print(f"Refit Perm {name:22s}: obs_R2={obs_r2:+.4f}, null_mean={null_r2s.mean():+.4f}, q95={np.percentile(null_r2s, 95):+.4f}, exc={b_exc}/{B_REFIT}, p={emp_p:.4f}")

pd.DataFrame(rows).to_csv(OUT_DIR / "FINAL_PERMUTATION_TESTS.csv", index=False)
print("Saved FINAL_PERMUTATION_TESTS.csv")
