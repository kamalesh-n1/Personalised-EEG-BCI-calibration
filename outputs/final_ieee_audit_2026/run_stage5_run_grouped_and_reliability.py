import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
import scipy.stats as stats
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch_geometric.data import Data
from torch_geometric.loader import DataLoader
from torch_geometric.nn import GCNConv, global_mean_pool
from sklearn.linear_model import Ridge
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold, GridSearchCV

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
FEAT_DIR = REPO_ROOT / "outputs" / "features"
CONN_DIR = REPO_ROOT / "outputs" / "connectivity"

df_rg = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "run_grouped_target_sensitivity.csv")
sub_ids = df_rg["subject_id"].tolist()
y_rg = df_rg["comp_run_grouped"].to_numpy(float)
y_ts = df_rg["comp_trial_strat"].to_numpy(float)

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

ridge_grid = {"regressor__alpha": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0]}
svr_grid = {
    "regressor__C": [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0],
    "regressor__gamma": ["scale", "auto", 0.001, 0.01, 0.1],
    "regressor__epsilon": [0.001, 0.01, 0.1, 0.5, 1.0],
}

def run_grid_loso(X_mat, y_vec, est_fn, grid, seed=42):
    preds = np.zeros(len(y_vec))
    for i, sp in enumerate(splits):
        tr, te = sp["train_idx"], sp["test_idx"]
        pipe = Pipeline([("scaler", StandardScaler()), ("regressor", est_fn(seed + i))])
        cv = KFold(n_splits=5, shuffle=True, random_state=seed + i)
        gs = GridSearchCV(pipe, grid, cv=cv, scoring="neg_mean_squared_error", n_jobs=-1)
        gs.fit(X_mat[tr], y_vec[tr])
        preds[te] = gs.predict(X_mat[te])
    return preds

def run_rf_loso(X_mat, y_vec, seed=42):
    preds = np.zeros(len(y_vec))
    for i, sp in enumerate(splits):
        tr, te = sp["train_idx"], sp["test_idx"]
        pipe = Pipeline([
            ("scaler", StandardScaler()),
            ("regressor", RandomForestRegressor(n_estimators=100, max_depth=5, max_features="sqrt", random_state=seed + i, n_jobs=-1))
        ])
        pipe.fit(X_mat[tr], y_vec[tr])
        preds[te] = pipe.predict(X_mat[te])
    return preds

def build_top15_graph(X_mat, adj_mat, y_val):
    n_nodes = 64
    adj = adj_mat.copy()
    np.fill_diagonal(adj, 0.0)
    triu_i, triu_j = np.triu_indices(n_nodes, k=1)
    weights = adj[triu_i, triu_j]
    k_keep = max(1, int(round(len(weights) * 0.15)))
    top_k = np.argsort(weights)[::-1][:k_keep]
    selected_i = triu_i[top_k]
    selected_j = triu_j[top_k]
    deg = np.zeros(n_nodes, dtype=int)
    for k in top_k:
        deg[triu_i[k]] += 1
        deg[triu_j[k]] += 1
    for iso in np.where(deg == 0)[0]:
        best_n = int(np.argmax(adj[iso, :]))
        if iso < best_n:
            selected_i = np.append(selected_i, iso)
            selected_j = np.append(selected_j, best_n)
        else:
            selected_i = np.append(selected_i, best_n)
            selected_j = np.append(selected_j, iso)
    src = np.concatenate([selected_i, selected_j])
    dst = np.concatenate([selected_j, selected_i])
    return Data(
        x=torch.tensor(X_mat, dtype=torch.float32),
        edge_index=torch.tensor(np.vstack([src, dst]), dtype=torch.long),
        edge_weight=torch.tensor(adj[src, dst], dtype=torch.float32),
        y=torch.tensor([y_val], dtype=torch.float32),
        num_nodes=n_nodes,
    )

class PrimaryGCN(nn.Module):
    def __init__(self, in_channels=10, hidden_channels=64, dropout=0.2):
        super().__init__()
        self.conv1 = GCNConv(in_channels, hidden_channels)
        self.conv2 = GCNConv(hidden_channels, hidden_channels)
        self.conv3 = GCNConv(hidden_channels, hidden_channels)
        self.dropout = dropout
        self.head = nn.Linear(hidden_channels, 1)

    def forward(self, x, edge_index, edge_weight, batch):
        x = F.relu(self.conv1(x, edge_index, edge_weight))
        x = F.dropout(x, p=self.dropout, training=self.training)
        x = F.relu(self.conv2(x, edge_index, edge_weight))
        x = F.dropout(x, p=self.dropout, training=self.training)
        x = F.relu(self.conv3(x, edge_index, edge_weight))
        return self.head(global_mean_pool(x, batch))

def run_gcn_loso(graphs, base_seed=42):
    preds = np.zeros(len(graphs))
    for i in range(len(graphs)):
        test_g = graphs[i]
        pool = [graphs[j] for j in range(len(graphs)) if j != i]
        rng = np.random.RandomState(base_seed + i)
        perm = rng.permutation(len(pool))
        val_set = [pool[idx] for idx in perm[:11]]
        tr_set = [pool[idx] for idx in perm[11:]]
        tr_loader = DataLoader(tr_set, batch_size=16, shuffle=True)
        val_loader = DataLoader(val_set, batch_size=16, shuffle=False)
        te_loader = DataLoader([test_g], batch_size=1, shuffle=False)
        torch.manual_seed(base_seed + i)
        model = PrimaryGCN()
        opt = torch.optim.AdamW(model.parameters(), lr=0.005, weight_decay=1e-4)
        sched = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode="min", factor=0.5, patience=8)
        best_val, best_state, pat = float("inf"), None, 0
        for _ in range(150):
            model.train()
            for b in tr_loader:
                opt.zero_grad()
                out = model(b.x, b.edge_index, b.edge_weight, b.batch).view(-1)
                loss = F.mse_loss(out, b.y.view(-1))
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
            model.eval()
            vloss = 0.0
            with torch.no_grad():
                for b in val_loader:
                    out = model(b.x, b.edge_index, b.edge_weight, b.batch).view(-1)
                    vloss += F.mse_loss(out, b.y.view(-1), reduction="sum").item()
            vloss /= len(val_set)
            sched.step(vloss)
            if vloss < best_val - 1e-6:
                best_val = vloss
                best_state = {k: v.clone() for k, v in model.state_dict().items()}
                pat = 0
            else:
                pat += 1
                if pat >= 25:
                    break
        if best_state is not None:
            model.load_state_dict(best_state)
        model.eval()
        with torch.no_grad():
            for b in te_loader:
                preds[i] = model(b.x, b.edge_index, b.edge_weight, b.batch).view(-1).item()
    return np.clip(preds, 0.0, 1.0)

print("Running full LOSO retraining on Run-Grouped Target (N=109)...")
p_comb = run_grid_loso(Xcomb, y_rg, lambda s: Ridge(random_state=s), ridge_grid)
p_wpli = run_grid_loso(Xwpli, y_rg, lambda s: Ridge(random_state=s), ridge_grid)
p_r640 = run_grid_loso(X640, y_rg, lambda s: Ridge(random_state=s), ridge_grid)
p_svr640 = run_grid_loso(X640, y_rg, lambda s: SVR(), svr_grid)
p_rf640 = run_rf_loso(X640, y_rg)
graphs_rg = [build_top15_graph(Xnode_list[i], adj_list[i], y_rg[i]) for i in range(len(y_rg))]
p_gcn = run_gcn_loso(graphs_rg, base_seed=42)
p_hyb = 0.5 * (p_gcn + p_rf640)
p_mean = (y_rg.sum() - y_rg) / (len(y_rg) - 1)

df_preds = pd.DataFrame({
    "subject_id": sub_ids,
    "comp_trial_strat": y_ts,
    "comp_run_grouped": y_rg,
    "pred_ridge_psd_wpli_2656d": p_comb,
    "pred_ridge_wpli_2016d": p_wpli,
    "pred_ridge_spectral_640d": p_r640,
    "pred_svr_spectral_640d": p_svr640,
    "pred_rf_spectral_640d": p_rf640,
    "pred_primary_gcn_seed42": p_gcn,
    "pred_hybrid_seed42": p_hyb,
    "pred_mean_baseline": p_mean,
})
df_preds.to_csv(OUT_DIR / "run_grouped_loso_retrained_predictions.csv", index=False)

def metrics_ci(yt, yp):
    r, p = stats.pearsonr(yt, yp) if np.std(yp) > 0 else (np.nan, np.nan)
    rho, _ = stats.spearmanr(yt, yp) if np.std(yp) > 0 else (np.nan, np.nan)
    err = yt - yp
    r2 = 1.0 - np.sum(err**2) / np.sum((yt - yt.mean())**2)
    mae = 100 * np.mean(np.abs(err))
    rmse = 100 * np.sqrt(np.mean(err**2))
    rng = np.random.default_rng(0)
    idx = rng.integers(0, len(yt), size=(1000, len(yt)))
    b_r, b_r2, b_mae, b_rmse = [], [], [], []
    for ii in idx:
        yy, pp = yt[ii], yp[ii]
        b_r.append(np.corrcoef(yy, pp)[0, 1] if np.std(pp) > 0 else np.nan)
        ee = yy - pp
        b_r2.append(1.0 - np.sum(ee**2) / np.sum((yy - yy.mean())**2))
        b_mae.append(100 * np.mean(np.abs(ee)))
        b_rmse.append(100 * np.sqrt(np.mean(ee**2)))
    return {
        "r": float(r), "r_ci": list(np.percentile(b_r, [2.5, 97.5])),
        "p": float(p), "rho": float(rho),
        "R2": float(r2), "R2_ci": list(np.percentile(b_r2, [2.5, 97.5])),
        "MAE": float(mae), "MAE_ci": list(np.percentile(b_mae, [2.5, 97.5])),
        "RMSE": float(rmse), "RMSE_ci": list(np.percentile(b_rmse, [2.5, 97.5])),
    }

rows = []
for name, p in [
    ("Ridge PSD+wPLI (2656-D)", p_comb),
    ("Ridge wPLI (2016-D)", p_wpli),
    ("Widened Ridge (640-D)", p_r640),
    ("Random Forest (640-D)", p_rf640),
    ("Widened SVR (640-D)", p_svr640),
    ("Primary GCN (seed 42)", p_gcn),
    ("Hybrid Ensemble (seed 42)", p_hyb),
    ("Mean Baseline", p_mean),
]:
    m = metrics_ci(y_rg, p)
    rows.append({
        "Model": name,
        "r": m["r"], "r_ci_lo": m["r_ci"][0], "r_ci_hi": m["r_ci"][1],
        "p_value": m["p"], "rho": m["rho"],
        "R2": m["R2"], "R2_ci_lo": m["R2_ci"][0], "R2_ci_hi": m["R2_ci"][1],
        "MAE_pp": m["MAE"], "MAE_ci_lo": m["MAE_ci"][0], "MAE_ci_hi": m["MAE_ci"][1],
        "RMSE_pp": m["RMSE"], "RMSE_ci_lo": m["RMSE_ci"][0], "RMSE_ci_hi": m["RMSE_ci"][1],
    })
    print(f"  Retrained Run-Grouped | {name:26s} | r={m['r']:.4f} | R2={m['R2']:+.4f} | MAE={m['MAE']:.2f} | RMSE={m['RMSE']:.2f}")

pd.DataFrame(rows).to_csv(OUT_DIR / "FINAL_RUN_GROUPED_TARGET.csv", index=False)
print("Saved FINAL_RUN_GROUPED_TARGET.csv")
