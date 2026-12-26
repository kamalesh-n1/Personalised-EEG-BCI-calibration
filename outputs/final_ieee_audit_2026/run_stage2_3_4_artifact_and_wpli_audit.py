import sys
from pathlib import Path
import json
import numpy as np
import pandas as pd
import mne
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch_geometric.data import Data
from torch_geometric.loader import DataLoader
from torch_geometric.nn import GCNConv, global_mean_pool
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold, GridSearchCV
import scipy.stats as stats

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src"))

from resting_state.connectivity import WPLIEstimator
from resting_state.spectral import compute_epoch_psd, extract_band_powers, load_config as load_s6_cfg

OUT_DIR = Path(__file__).resolve().parent
EPOCH_DIR = REPO_ROOT / "outputs" / "preprocessed" / "epochs"
FEAT_DIR = REPO_ROOT / "outputs" / "features"
CONN_DIR = REPO_ROOT / "outputs" / "connectivity"

s6_cfg = load_s6_cfg(REPO_ROOT / "configs" / "stage6_spectral_features.yaml")
oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
sub_ids = oof["subject_id"].tolist()
y = oof["actual_mi_accuracy"].to_numpy(float)

with open(REPO_ROOT / "outputs" / "benchmark" / "loso_splits.json") as fp:
    splits = json.load(fp)

# ---------------------------------------------------------------------------
# 1. VERIFY WPLI BAND (8-13 vs 8-12) & EPOCH REPRODUCTION ON S001-S005
# ---------------------------------------------------------------------------
est = WPLIEstimator()
ep_s1_r1 = mne.read_epochs(EPOCH_DIR / "S001_R01_epochs-epo.fif", preload=True, verbose=False)
data_s1_r1 = ep_s1_r1.get_data()
sfreq_s1_r1 = float(ep_s1_r1.info["sfreq"])

w_8_13 = est.compute(data_s1_r1, sfreq_s1_r1, 8.0, 13.0)
w_8_12 = est.compute(data_s1_r1, sfreq_s1_r1, 8.0, 12.0)
w_saved = np.load(CONN_DIR / "stage7_s001" / "S001_R01_alpha_wpli.npy")

print(f"S001 R01 wPLI vs saved (8-13 Hz): max_abs_diff = {np.max(np.abs(w_8_13 - w_saved)):.6e}")
print(f"S001 R01 wPLI vs saved (8-12 Hz): max_abs_diff = {np.max(np.abs(w_8_12 - w_saved)):.6e}")
print(f"w_saved symmetric={np.allclose(w_saved, w_saved.T)}, diag_zero={np.allclose(np.diag(w_saved), 0.0)}, min={w_saved.min():.4f}, max={w_saved.max():.4f}")

# Verify PSD reproduction on S001 R01
psd_s1, freqs_s1 = compute_epoch_psd(ep_s1_r1, s6_cfg)
bp_s1 = extract_band_powers(psd_s1, freqs_s1, s6_cfg["bands"])
df_bp_saved = pd.read_csv(FEAT_DIR / "stage6_s001" / "S001_R01_band_powers.csv", index_col=0)
rel_cols = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]
bp_calc = np.column_stack([bp_s1["relative"][b] for b in ["delta", "theta", "alpha", "beta", "gamma"]])
print(f"S001 R01 PSD relative vs saved: max_abs_diff = {np.max(np.abs(bp_calc - df_bp_saved[rel_cols].values)):.6e}")

# ---------------------------------------------------------------------------
# 2. RECOMPUTE FEATURES & CONNECTIVITY UNDER ARTIFACT REJECTION CONFIGS
# ---------------------------------------------------------------------------
def extract_cleaned_dataset(mode: str, thresh_uv: float):
    """
    mode='abs' -> reject epochs with max(|x|) > thresh_uv * 1e-6 V
    mode='ptp' -> reject epochs with max(ptp(x)) > thresh_uv * 1e-6 V
    Returns valid_idx, X640, Xwpli, Xnode_list, adj_list, retention_records
    """
    thresh_v = thresh_uv * 1e-6
    Xnode_list, adj_list, valid_indices, rec_rows = [], [], [], []
    for idx, sub in enumerate(sub_ids):
        sub_l = sub.lower()
        ep_r01 = mne.read_epochs(EPOCH_DIR / f"{sub}_R01_epochs-epo.fif", preload=True, verbose=False)
        ep_r02 = mne.read_epochs(EPOCH_DIR / f"{sub}_R02_epochs-epo.fif", preload=True, verbose=False)

        def filter_epochs(ep):
            d = ep.get_data()  # (n_ep, 64, n_times) in Volts
            if mode == "abs":
                vals = np.max(np.abs(d), axis=(1, 2))
            else:
                vals = np.max(np.ptp(d, axis=2), axis=1)
            keep = vals <= thresh_v
            return ep[keep] if np.any(keep) else None, int(len(d)), int(np.sum(keep))

        c1, tot1, kept1 = filter_epochs(ep_r01)
        c2, tot2, kept2 = filter_epochs(ep_r02)
        rec_rows.append({
            "subject_id": sub,
            "r01_total": tot1, "r01_kept": kept1,
            "r02_total": tot2, "r02_kept": kept2,
            "total_kept": kept1 + kept2,
            "retained_both_runs": (kept1 > 0 and kept2 > 0),
        })
        if c1 is None or c2 is None:
            continue

        psd1, f1 = compute_epoch_psd(c1, s6_cfg)
        psd2, f2 = compute_epoch_psd(c2, s6_cfg)
        bp1 = extract_band_powers(psd1, f1, s6_cfg["bands"])
        bp2 = extract_band_powers(psd2, f2, s6_cfg["bands"])
        bands = ["delta", "theta", "alpha", "beta", "gamma"]
        eo_rel = np.column_stack([bp1["relative"][b] for b in bands])
        ec_rel = np.column_stack([bp2["relative"][b] for b in bands])
        Xnode_list.append(np.hstack([eo_rel, ec_rel]))

        w1 = est.compute(c1.get_data(), float(c1.info["sfreq"]), 8.0, 13.0)
        w2 = est.compute(c2.get_data(), float(c2.info["sfreq"]), 8.0, 13.0)
        adj_list.append(0.5 * (w1 + w2))
        valid_indices.append(idx)

    return np.array(valid_indices), Xnode_list, adj_list, pd.DataFrame(rec_rows)

# Helper models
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

def run_ridge_loso(X_mat, y_vec, seed=42):
    preds = np.zeros(len(y_vec))
    grid = {"regressor__alpha": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0]}
    n = len(y_vec)
    for i in range(n):
        tr = [j for j in range(n) if j != i]
        pipe = Pipeline([("scaler", StandardScaler()), ("regressor", Ridge(random_state=seed + i))])
        cv = KFold(n_splits=5, shuffle=True, random_state=seed + i)
        gs = GridSearchCV(pipe, grid, cv=cv, scoring="neg_mean_squared_error", n_jobs=-1)
        gs.fit(X_mat[tr], y_vec[tr])
        preds[i] = gs.predict(X_mat[[i]])[0]
    return preds

def run_rf_loso(X_mat, y_vec, seed=42):
    preds = np.zeros(len(y_vec))
    n = len(y_vec)
    for i in range(n):
        tr = [j for j in range(n) if j != i]
        pipe = Pipeline([
            ("scaler", StandardScaler()),
            ("regressor", RandomForestRegressor(n_estimators=100, max_depth=5, max_features="sqrt", random_state=seed + i, n_jobs=-1))
        ])
        pipe.fit(X_mat[tr], y_vec[tr])
        preds[i] = pipe.predict(X_mat[[i]])[0]
    return preds

def eval_metrics(yt, yp):
    r, p = stats.pearsonr(yt, yp)
    rho, _ = stats.spearmanr(yt, yp)
    err = yt - yp
    r2 = 1.0 - np.sum(err**2) / np.sum((yt - yt.mean())**2)
    return dict(r=float(r), p=float(p), rho=float(rho), R2=float(r2), MAE=float(100*np.mean(np.abs(err))), RMSE=float(100*np.sqrt(np.mean(err**2))))

# Run Artifact-Cleaned Pipeline: Absolute |x| <= 300 uV (retains all 109 subjects!)
print("\nRunning Artifact-Cleaned Pipeline: Absolute |x| <= 300 uV (N=109)...")
v_idx, Xn_abs300, adj_abs300, df_ret_abs300 = extract_cleaned_dataset("abs", 300.0)
df_ret_abs300.to_csv(OUT_DIR / "artifact_retention_abs300_per_subject.csv", index=False)
print(f"abs_300uV retained subjects: {len(v_idx)}/109, min_kept={df_ret_abs300['total_kept'].min()}, mean_kept={df_ret_abs300['total_kept'].mean():.2f}")

y_clean = y[v_idx]
X640_c = np.array([x.flatten() for x in Xn_abs300])
triu_idx = np.triu_indices(64, k=1)
Xwpli_c = np.array([a[triu_idx] for a in adj_abs300])
Xcomb_c = np.hstack([X640_c, Xwpli_c])

p_ridge640_c = run_ridge_loso(X640_c, y_clean)
p_rf640_c = run_rf_loso(X640_c, y_clean)
p_wpli_c = run_ridge_loso(Xwpli_c, y_clean)
p_comb_c = run_ridge_loso(Xcomb_c, y_clean)
graphs_c = [build_top15_graph(Xn_abs300[i], adj_abs300[i], y_clean[i]) for i in range(len(y_clean))]
p_gcn_c = run_gcn_loso(graphs_c, base_seed=42)
p_hyb_c = 0.5 * (p_gcn_c + p_rf640_c)

pd.DataFrame({
    "subject_id": [sub_ids[i] for i in v_idx],
    "actual_mi_accuracy": y_clean,
    "pred_ridge_psd_wpli_2656d": p_comb_c,
    "pred_ridge_wpli_2016d": p_wpli_c,
    "pred_ridge_spectral_640d": p_ridge640_c,
    "pred_rf_spectral_640d": p_rf640_c,
    "pred_primary_gcn_seed42": p_gcn_c,
    "pred_hybrid_seed42": p_hyb_c,
}).to_csv(OUT_DIR / "artifact_cleaned_abs300_loso_predictions.csv", index=False)

summary_rows = []
for name, p in [
    ("abs_300uV | Ridge PSD+wPLI (2656-D)", p_comb_c),
    ("abs_300uV | Ridge wPLI (2016-D)", p_wpli_c),
    ("abs_300uV | Widened Ridge (640-D)", p_ridge640_c),
    ("abs_300uV | Random Forest (640-D)", p_rf640_c),
    ("abs_300uV | Primary GCN (seed 42)", p_gcn_c),
    ("abs_300uV | Hybrid Ensemble", p_hyb_c),
]:
    m = eval_metrics(y_clean, p)
    summary_rows.append({"Condition": name, "N_subjects": len(v_idx), **m})
    print(f"  {name:38s} | r={m['r']:.4f} (p={m['p']:.2e}) | rho={m['rho']:.4f} | R2={m['R2']:+.4f} | MAE={m['MAE']:.2f} | RMSE={m['RMSE']:.2f}")

pd.DataFrame(summary_rows).to_csv(OUT_DIR / "FINAL_ARTIFACT_SENSITIVITY.csv", index=False)
print("Saved FINAL_ARTIFACT_SENSITIVITY.csv")
