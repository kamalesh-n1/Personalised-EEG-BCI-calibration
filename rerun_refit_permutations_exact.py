"""Task 7: Exact 1000-permutation refit test for combined (2,656-D), wPLI (2,016-D),
and spectral (640-D) Ridge using the exact same 5-fold KFold(shuffle=True, random_state=42+i)
and 9-decade alpha grid [1e-3 .. 1e5] as rerun_tabular.py.
"""
import time
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler
from common import load_features, load_target

ALPHAS = [10.0 ** k for k in range(-3, 6)]


def precompute_5fold_dual_ridge(X_mat: np.ndarray, alphas=ALPHAS):
    n = len(X_mat)
    ops = []
    for i in range(n):
        tr = np.arange(n) != i
        sc = StandardScaler().fit(X_mat[tr])
        X_tr = sc.transform(X_mat[tr])
        X_te = sc.transform(X_mat[[i]])

        # Outer model operators for each alpha
        K_tr = X_tr @ X_tr.T
        K_te = X_te @ X_tr.T
        evals, evecs = np.linalg.eigh(K_tr)
        outer_ops = []
        for a in alphas:
            inv_K = (evecs / (evals + a)) @ evecs.T
            pred_vec = (K_te @ inv_K).ravel()
            outer_ops.append(pred_vec)

        # Inner 5-fold CV operators (identical split to rerun_tabular.py)
        kf = KFold(5, shuffle=True, random_state=42 + i)
        inner_ops = []
        for itr, ival in kf.split(X_tr):
            sc_in = StandardScaler().fit(X_tr[itr])
            Z_tr = sc_in.transform(X_tr[itr])
            Z_val = sc_in.transform(X_tr[ival])
            Ki_tr = Z_tr @ Z_tr.T
            Ki_val = Z_val @ Z_tr.T
            ev_i, ec_i = np.linalg.eigh(Ki_tr)
            alpha_mats = []
            for a in alphas:
                inv_Ki = (ec_i / (ev_i + a)) @ ec_i.T
                alpha_mats.append(Ki_val @ inv_Ki)
            inner_ops.append((itr, ival, alpha_mats))

        ops.append((tr, i, outer_ops, inner_ops))
    return ops


def run_batch_perm_ridge(ops, Y_perm: np.ndarray) -> np.ndarray:
    B, n = Y_perm.shape
    preds = np.zeros((B, n), dtype=np.float64)
    n_alphas = len(ALPHAS)
    for tr, te_idx, outer_ops, inner_ops in ops:
        Y_tr = Y_perm[:, tr]  # (B, n-1)
        sse_sum = np.zeros((n_alphas, B), dtype=np.float64)
        for itr, ival, alpha_mats in inner_ops:
            Y_itr = Y_tr[:, itr]
            y_m = Y_itr.mean(axis=1, keepdims=True)
            Y_ic = Y_itr - y_m
            Y_ival = Y_tr[:, ival]
            for a_idx, P_val in enumerate(alpha_mats):
                pred_val = y_m + Y_ic @ P_val.T
                sse_sum[a_idx] += np.sum((Y_ival - pred_val) ** 2, axis=1)
        best_a = np.argmin(sse_sum, axis=0)  # (B,)
        y_mean_tr = Y_tr.mean(axis=1)
        Y_tr_c = Y_tr - y_mean_tr[:, None]
        p_te = np.zeros(B, dtype=np.float64)
        for a_idx, pred_vec in enumerate(outer_ops):
            mask = best_a == a_idx
            if np.any(mask):
                p_te[mask] = y_mean_tr[mask] + Y_tr_c[mask] @ pred_vec
        preds[:, te_idx] = p_te

    err = Y_perm - preds
    ss_res = np.sum(err ** 2, axis=1)
    ss_tot = np.sum((Y_perm - Y_perm.mean(axis=1, keepdims=True)) ** 2, axis=1)
    return 1.0 - ss_res / ss_tot


if __name__ == "__main__":
    t0 = time.time()
    feats = load_features()
    target = load_target("primary")
    subs = list(feats)
    y = np.array([target[s] for s in subs])
    spec = np.array([feats[s][0].ravel() for s in subs])
    wpli = np.array([feats[s][1][np.triu_indices(64, 1)] for s in subs])
    comb = np.hstack([spec, wpli])

    tab = pd.read_csv("rerun_tabular_primary.csv")
    B = 1000
    rng = np.random.default_rng(142)
    Y_perm = np.array([rng.permutation(y) for _ in range(B)])

    rows = []
    for name, Xm, col in [
        ("Ridge_PSD_wPLI_2656D", comb, "ridge_combined"),
        ("Ridge_wPLI_2016D", wpli, "ridge_wpli"),
        ("Ridge_Spectral_640D", spec, "ridge_spectral"),
    ]:
        p_obs = tab[col].to_numpy(float)
        obs_r2 = float(1.0 - np.sum((y - p_obs) ** 2) / np.sum((y - y.mean()) ** 2))
        ops = precompute_5fold_dual_ridge(Xm)
        null_r2 = run_batch_perm_ridge(ops, Y_perm)
        b_exc = int(np.sum(null_r2 >= obs_r2))
        p_val = float((b_exc + 1) / (B + 1))
        rows.append({
            "Model": name,
            "B": B,
            "Obs_R2": obs_r2,
            "Null_R2_Mean": float(null_r2.mean()),
            "Null_R2_q95": float(np.quantile(null_r2, 0.95)),
            "N_exceedances": b_exc,
            "Empirical_p": p_val,
        })
        print(f"{name:22s}: obs_R2={obs_r2:+.4f}, null_mean={null_r2.mean():+.4f}, q95={np.quantile(null_r2, 0.95):+.4f}, b={b_exc}, p={p_val:.4f}")

    df_out = pd.DataFrame(rows)
    df_out.to_csv("rerun_refit_permutations_1000.csv", index=False)
    print(f"Done in {time.time() - t0:.1f}s")
