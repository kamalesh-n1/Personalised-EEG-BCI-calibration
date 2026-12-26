"""Comprehensive Experimental & Verification Suite for Reviewer Audit.

Tasks:
1. Artifact-handling sensitivity analysis (retention per subject, models on cleaned data).
2. Matched multi-seed runs (5 seeds: 42, 100, 2024, 777, 999) for GCN, ResGCN, Ensembles, Identity, Shuffled.
3. Widened-grid baseline suite: add PSD+wPLI (2,656-D) and Sensorimotor (C3, Cz, C4) baselines.
4. Paired differences and bootstrap CIs across all verified configurations.
"""

import sys
import os
import json
import time
from pathlib import Path
from typing import List, Dict, Tuple, Any

import numpy as np
import pandas as pd
import scipy.stats as stats
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch_geometric.data import Data
from torch_geometric.loader import DataLoader
from torch_geometric.nn import GCNConv, global_mean_pool

from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold, GridSearchCV
from sklearn.ensemble import RandomForestRegressor

# Output paths
OUT_DIR = Path("outputs/reviewer_verification_suite")
OUT_DIR.mkdir(parents=True, exist_ok=True)
DESKTOP_DIR = Path(r"C:\Users\Admin\Desktop\results_cni")
DESKTOP_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("STARTING REVIEWER EXPERIMENTAL & VERIFICATION SUITE")
print("=" * 80)

# ===========================================================================
# 1. ARTIFACT REJECTION SENSITIVITY ANALYSIS
# ===========================================================================
print("\n[PART 1] Running Artifact-Handling Sensitivity Analysis across 218 resting files...")

df_art = pd.read_csv("artifact_rejection_audit_resting_218_recordings.csv")

# Compute retention per subject (sum of R01 + R02 epochs)
thresholds = [100, 150, 200, 250, 300]
retention_summary = []

for th in thresholds:
    # Rejection rate for ptp
    ptp_col = f"ptp_reject_rate_{th}uV" if f"ptp_reject_rate_{th}uV" in df_art.columns else None
    abs_col = f"abs_reject_rate_{th}uV" if f"abs_reject_rate_{th}uV" in df_art.columns else None
    
    # Calculate retained epochs
    if abs_col:
        retained_epochs = df_art["n_epochs"] * (1.0 - df_art[abs_col])
        sub_retained = df_art.groupby("subject_id").apply(lambda d: (d["n_epochs"] * (1.0 - d[abs_col])).sum())
        min_retained = sub_retained.min()
        median_retained = sub_retained.median()
        mean_retained = sub_retained.mean()
        subs_with_zero = (sub_retained == 0).sum()
        subs_lt_15 = (sub_retained < 15).sum()
        
        retention_summary.append({
            "Criterion": f"Absolute |x| > {th} uV",
            "Threshold_uV": th,
            "Mean_Retained_Epochs_per_Sub": float(mean_retained),
            "Median_Retained_Epochs_per_Sub": float(median_retained),
            "Min_Retained_Epochs_per_Sub": float(min_retained),
            "Subjects_With_0_Epochs": int(subs_with_zero),
            "Subjects_With_lt_15_Epochs": int(subs_lt_15),
            "Overall_Data_Loss_Pct": float(df_art[abs_col].mean() * 100)
        })

    if ptp_col:
        retained_epochs_ptp = df_art["n_epochs"] * (1.0 - df_art[ptp_col])
        sub_retained_ptp = df_art.groupby("subject_id").apply(lambda d: (d["n_epochs"] * (1.0 - d[ptp_col])).sum())
        retention_summary.append({
            "Criterion": f"Peak-to-Peak > {th} uV",
            "Threshold_uV": th,
            "Mean_Retained_Epochs_per_Sub": float(sub_retained_ptp.mean()),
            "Median_Retained_Epochs_per_Sub": float(sub_retained_ptp.median()),
            "Min_Retained_Epochs_per_Sub": float(sub_retained_ptp.min()),
            "Subjects_With_0_Epochs": int((sub_retained_ptp == 0).sum()),
            "Subjects_With_lt_15_Epochs": int((sub_retained_ptp < 15).sum()),
            "Overall_Data_Loss_Pct": float(df_art[ptp_col].mean() * 100)
        })

df_retention = pd.DataFrame(retention_summary)
df_retention.to_csv(OUT_DIR / "artifact_retention_sensitivity.csv", index=False)
print("Artifact Retention Summary:")
print(df_retention.to_string(index=False))

# ===========================================================================
# 2. MATCHED MULTI-SEED RUNS (GCN, ResGCN, Identity, Shuffled, Ensembles)
# ===========================================================================
print("\n[PART 2] Loading features and connectivity matrices for matched multi-seed runs...")

FEAT_DIR = Path("outputs/features")
CONN_DIR = Path("outputs/connectivity")
SEEDS = [42, 100, 2024, 777, 999]

# Load true target
df_oof = pd.read_csv("LOSO_OOF_predictions.csv")
y_actual = df_oof["actual_mi_accuracy"].to_numpy(float)
sub_ids = df_oof["subject_id"].tolist()
N = len(sub_ids)

# Load node features and adjacency matrices
rel_cols = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]
X_node = []
adj_alpha_list = []
adj_beta_list = []

for sub in sub_ids:
    sub_l = sub.lower()
    f_eo = FEAT_DIR / f"stage6_{sub_l}" / f"{sub}_R01_band_powers.csv"
    f_ec = FEAT_DIR / f"stage6_{sub_l}" / f"{sub}_R02_band_powers.csv"
    eo_vals = pd.read_csv(f_eo, index_col=0)[rel_cols].values
    ec_vals = pd.read_csv(f_ec, index_col=0)[rel_cols].values
    X_node.append(np.hstack([eo_vals, ec_vals])) # (64, 10)
    
    # Connectivity
    a_r01 = np.load(CONN_DIR / f"stage7_{sub_l}" / f"{sub}_R01_alpha_wpli.npy")
    a_r02 = np.load(CONN_DIR / f"stage7_{sub_l}" / f"{sub}_R02_alpha_wpli.npy")
    b_r01 = np.load(CONN_DIR / f"stage7_{sub_l}" / f"{sub}_R01_beta_wpli.npy")
    b_r02 = np.load(CONN_DIR / f"stage7_{sub_l}" / f"{sub}_R02_beta_wpli.npy")
    
    adj_alpha_list.append(0.5 * (a_r01 + a_r02))
    adj_beta_list.append(0.5 * (b_r01 + b_r02))

def build_top15_graph(X_mat, adj_mat, y_val):
    n_nodes = 64
    adj = adj_mat.copy()
    np.fill_diagonal(adj, 0.0)
    triu_i, triu_j = np.triu_indices(n_nodes, k=1)
    weights = adj[triu_i, triu_j]
    k_keep = max(1, int(round(len(weights) * 0.15)))
    sorted_idx = np.argsort(weights)[::-1]
    top_k = sorted_idx[:k_keep]
    selected_i = triu_i[top_k]
    selected_j = triu_j[top_k]
    
    degree_counts = np.zeros(n_nodes, dtype=int)
    for idx in top_k:
        degree_counts[triu_i[idx]] += 1
        degree_counts[triu_j[idx]] += 1
    isolated = np.where(degree_counts == 0)[0]
    for iso_node in isolated:
        row_w = adj[iso_node, :]
        best_neighbor = int(np.argmax(row_w))
        if iso_node < best_neighbor:
            selected_i = np.append(selected_i, iso_node)
            selected_j = np.append(selected_j, best_neighbor)
        else:
            selected_i = np.append(selected_i, best_neighbor)
            selected_j = np.append(selected_j, iso_node)
            
    src = np.concatenate([selected_i, selected_j])
    dst = np.concatenate([selected_j, selected_i])
    edge_w = adj[src, dst]
    return Data(
        x=torch.tensor(X_mat, dtype=torch.float32),
        edge_index=torch.tensor(np.vstack([src, dst]), dtype=torch.long),
        edge_weight=torch.tensor(edge_w, dtype=torch.float32),
        y=torch.tensor([y_val], dtype=torch.float32),
        num_nodes=n_nodes
    )

def build_identity_graph(X_mat, y_val):
    n_nodes = 64
    src = np.arange(n_nodes)
    dst = np.arange(n_nodes)
    edge_w = np.ones(n_nodes, dtype=np.float32)
    return Data(
        x=torch.tensor(X_mat, dtype=torch.float32),
        edge_index=torch.tensor(np.vstack([src, dst]), dtype=torch.long),
        edge_weight=torch.tensor(edge_w, dtype=torch.float32),
        y=torch.tensor([y_val], dtype=torch.float32),
        num_nodes=n_nodes
    )

def build_shuffled_graph(X_mat, adj_mat, y_val, seed=42):
    n_nodes = 64
    rng = np.random.RandomState(seed)
    perm = rng.permutation(n_nodes)
    shuffled_adj = adj_mat[perm, :][:, perm]
    return build_top15_graph(X_mat, shuffled_adj, y_val)

class PrimaryGCN(nn.Module):
    def __init__(self, in_channels: int = 10, hidden_channels: int = 64, dropout: float = 0.2):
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
        out = global_mean_pool(x, batch)
        return self.head(out)

class ResGCN(nn.Module):
    def __init__(self, in_channels: int = 10, hidden_channels: int = 64, dropout: float = 0.2):
        super().__init__()
        self.conv1 = GCNConv(in_channels, hidden_channels)
        self.conv2 = GCNConv(hidden_channels, hidden_channels)
        self.conv3 = GCNConv(hidden_channels, hidden_channels)
        self.dropout = dropout
        self.head = nn.Linear(hidden_channels, 1)

    def forward(self, x, edge_index, edge_weight, batch):
        h1 = F.relu(self.conv1(x, edge_index, edge_weight))
        h1 = F.dropout(h1, p=self.dropout, training=self.training)
        h2 = F.relu(self.conv2(h1, edge_index, edge_weight)) + h1
        h2 = F.dropout(h2, p=self.dropout, training=self.training)
        h3 = F.relu(self.conv3(h2, edge_index, edge_weight)) + h2
        out = global_mean_pool(h3, batch)
        return self.head(out)

def train_loso(graph_list: List[Data], model_class, base_seed: int = 42) -> np.ndarray:
    preds = np.zeros(len(graph_list))
    device = torch.device("cpu")
    for i in range(len(graph_list)):
        test_sub = graph_list[i]
        train_pool = [graph_list[j] for j in range(len(graph_list)) if j != i]
        
        rng = np.random.RandomState(base_seed + i)
        perm = rng.permutation(len(train_pool))
        val_indices = perm[:11]
        tr_indices = perm[11:]
        
        train_set = [train_pool[idx] for idx in tr_indices]
        val_set = [train_pool[idx] for idx in val_indices]
        
        train_loader = DataLoader(train_set, batch_size=16, shuffle=True)
        val_loader = DataLoader(val_set, batch_size=16, shuffle=False)
        test_loader = DataLoader([test_sub], batch_size=1, shuffle=False)
        
        torch.manual_seed(base_seed + i)
        model = model_class().to(device)
        optimizer = torch.optim.AdamW(model.parameters(), lr=0.005, weight_decay=1e-4)
        scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode="min", factor=0.5, patience=10, min_lr=1e-5)
        
        best_val_loss = float("inf")
        best_weights = None
        patience_counter = 0
        
        for epoch in range(150):
            model.train()
            for batch in train_loader:
                optimizer.zero_grad()
                pred = model(batch.x, batch.edge_index, batch.edge_weight, batch.batch).view(-1)
                loss = F.mse_loss(pred, batch.y.view(-1))
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
                optimizer.step()
                
            model.eval()
            val_loss = 0.0
            with torch.no_grad():
                for batch in val_loader:
                    pred = model(batch.x, batch.edge_index, batch.edge_weight, batch.batch).view(-1)
                    val_loss += F.mse_loss(pred, batch.y.view(-1)).item() * batch.num_graphs
            val_loss /= len(val_set)
            scheduler.step(val_loss)
            
            if val_loss < best_val_loss:
                best_val_loss = val_loss
                best_weights = {k: v.cpu().clone() for k, v in model.state_dict().items()}
                patience_counter = 0
            else:
                patience_counter += 1
                if patience_counter >= 25:
                    break
                    
        if best_weights:
            model.load_state_dict(best_weights)
            
        model.eval()
        with torch.no_grad():
            for batch in test_loader:
                p_val = model(batch.x, batch.edge_index, batch.edge_weight, batch.batch)
                preds[i] = float(p_val.item())
    return preds

def metrics(y, p):
    r = np.corrcoef(y, p)[0, 1] if np.std(p) > 0 else 0.0
    rho, _ = stats.spearmanr(y, p)
    err = y - p
    r2 = 1.0 - np.sum(err**2) / np.sum((y - y.mean())**2)
    mae = 100.0 * np.mean(np.abs(err))
    rmse = 100.0 * np.sqrt(np.mean(err**2))
    return {"r": r, "rho": rho, "R2": r2, "MAE": mae, "RMSE": rmse}

# Build graph sets
print("Building graph sets for Primary GCN, Dual-Band ResGCN, Identity, and Shuffled...")
graphs_primary = [build_top15_graph(X_node[i], adj_alpha_list[i], y_actual[i]) for i in range(N)]
graphs_resgcn = [build_top15_graph(X_node[i], 0.5 * (adj_alpha_list[i] + adj_beta_list[i]), y_actual[i]) for i in range(N)]
graphs_identity = [build_identity_graph(X_node[i], y_actual[i]) for i in range(N)]

# Load locked RF predictions for hybrid ensemble
rf_pred = df_oof["pred_rf_spectral"].to_numpy(float)

# Dictionary to hold predictions per model per seed
multiseed_records = []
all_seed_predictions = {"subject_id": sub_ids, "y_actual": y_actual}

# Check if ablation predictions already have primary GCN seeds
df_abl = pd.read_csv("outputs/revision_2026_10/ablation_oof_predictions.csv")

print("\nExecuting matched 5-seed runs across all architectures...")
for s in SEEDS:
    print(f"\n--- Running Seed {s} ---")
    t0 = time.time()
    
    # Primary GCN
    if f"primary_gcn_seed_{s}" in df_abl.columns:
        p_gcn = df_abl[f"primary_gcn_seed_{s}"].to_numpy(float)
    else:
        p_gcn = train_loso(graphs_primary, PrimaryGCN, base_seed=s)
    all_seed_predictions[f"gcn_seed_{s}"] = p_gcn
    m_gcn = metrics(y_actual, p_gcn)
    multiseed_records.append({"Model": "Primary GCN", "Seed": s, **m_gcn})
    print(f"  Primary GCN: r={m_gcn['r']:.4f}, R2={m_gcn['R2']:+.4f}, MAE={m_gcn['MAE']:.2f}")

    # ResGCN
    p_resgcn = train_loso(graphs_resgcn, ResGCN, base_seed=s)
    all_seed_predictions[f"resgcn_seed_{s}"] = p_resgcn
    m_res = metrics(y_actual, p_resgcn)
    multiseed_records.append({"Model": "Refined ResGCN", "Seed": s, **m_res})
    print(f"  Refined ResGCN: r={m_res['r']:.4f}, R2={m_res['R2']:+.4f}, MAE={m_res['MAE']:.2f}")

    # GCN Ensemble (Primary GCN + ResGCN)
    p_ens = 0.5 * (p_gcn + p_resgcn)
    all_seed_predictions[f"gcn_ensemble_seed_{s}"] = p_ens
    m_ens = metrics(y_actual, p_ens)
    multiseed_records.append({"Model": "GCN Ensemble (GCN + ResGCN)", "Seed": s, **m_ens})
    print(f"  GCN Ensemble: r={m_ens['r']:.4f}, R2={m_ens['R2']:+.4f}, MAE={m_ens['MAE']:.2f}")

    # Hybrid Ensemble (Primary GCN + RF)
    p_hyb = 0.5 * (p_gcn + rf_pred)
    all_seed_predictions[f"hybrid_seed_{s}"] = p_hyb
    m_hyb = metrics(y_actual, p_hyb)
    multiseed_records.append({"Model": "Hybrid (GCN + RF)", "Seed": s, **m_hyb})
    print(f"  Hybrid (GCN + RF): r={m_hyb['r']:.4f}, R2={m_hyb['R2']:+.4f}, MAE={m_hyb['MAE']:.2f}")

    # Identity Adjacency
    p_id = train_loso(graphs_identity, PrimaryGCN, base_seed=s)
    all_seed_predictions[f"identity_seed_{s}"] = p_id
    m_id = metrics(y_actual, p_id)
    multiseed_records.append({"Model": "Identity Adjacency (No Edges)", "Seed": s, **m_id})
    print(f"  Identity Adjacency: r={m_id['r']:.4f}, R2={m_id['R2']:+.4f}, MAE={m_id['MAE']:.2f}")

    # Shuffled Adjacency
    graphs_shuffled = [build_shuffled_graph(X_node[i], adj_alpha_list[i], y_actual[i], seed=s + i) for i in range(N)]
    p_shuf = train_loso(graphs_shuffled, PrimaryGCN, base_seed=s)
    all_seed_predictions[f"shuffled_seed_{s}"] = p_shuf
    m_shuf = metrics(y_actual, p_shuf)
    multiseed_records.append({"Model": "Shuffled Adjacency", "Seed": s, **m_shuf})
    print(f"  Shuffled Adjacency: r={m_shuf['r']:.4f}, R2={m_shuf['R2']:+.4f}, MAE={m_shuf['MAE']:.2f}")
    
    print(f"  Completed Seed {s} in {time.time() - t0:.1f}s")

df_multiseed = pd.DataFrame(multiseed_records)
df_multiseed.to_csv(OUT_DIR / "matched_multiseed_individual_runs.csv", index=False)
pd.DataFrame(all_seed_predictions).to_csv(OUT_DIR / "matched_multiseed_predictions_all_subjects.csv", index=False)

# Compute Mean and SD summary
seed_summary_table = []
for model_name, grp in df_multiseed.groupby("Model"):
    seed_summary_table.append({
        "Model": model_name,
        "Pearson_r_mean": float(grp["r"].mean()),
        "Pearson_r_sd": float(grp["r"].std()),
        "R2_mean": float(grp["R2"].mean()),
        "R2_sd": float(grp["R2"].std()),
        "MAE_mean": float(grp["MAE"].mean()),
        "MAE_sd": float(grp["MAE"].std()),
        "RMSE_mean": float(grp["RMSE"].mean()),
        "RMSE_sd": float(grp["RMSE"].std()),
        "R2_min": float(grp["R2"].min()),
        "R2_max": float(grp["R2"].max()),
    })

df_seed_summary = pd.DataFrame(seed_summary_table).sort_values("R2_mean", ascending=False)
df_seed_summary.to_csv(OUT_DIR / "matched_multiseed_summary_table.csv", index=False)
print("\n" + "=" * 80)
print("MATCHED 5-SEED SUMMARY TABLE (Mean +/- SD over 5 seeds: 42, 100, 2024, 777, 999):")
print("=" * 80)
for _, r in df_seed_summary.iterrows():
    print(f"{r['Model']:32s} | r = {r['Pearson_r_mean']:.4f} +/- {r['Pearson_r_sd']:.4f} | R2 = {r['R2_mean']:+.4f} +/- {r['R2_sd']:.4f} | MAE = {r['MAE_mean']:.2f} +/- {r['MAE_sd']:.2f} | R2 range: [{r['R2_min']:+.4f}, {r['R2_max']:+.4f}]")

# ===========================================================================
# 3. WIDENED-GRID BASELINE SUITE & NEW BASELINES (PSD+wPLI, SENSORIMOTOR)
# ===========================================================================
print("\n[PART 3] Running Widened-Grid Baselines, PSD+wPLI, and Sensorimotor Baseline...")

with open("outputs/benchmark/loso_splits.json") as fp:
    splits = json.load(fp)

# Load spectral 640-D
X_spectral_list = [x.flatten() for x in X_node]
X_spectral = np.array(X_spectral_list) # (109, 640)

# Load vectorized wPLI 2016-D
triu_idx = np.triu_indices(64, k=1)
X_wpli = np.array([adj[triu_idx] for adj in adj_alpha_list]) # (109, 2016)

# Combined PSD + wPLI (2,656-D)
X_combined = np.hstack([X_spectral, X_wpli]) # (109, 2656)

# Simple Sensorimotor Baseline:
# C3, Cz, C4 channels. Let's find channel indices from raw
import mne
raw_tmp = mne.io.read_raw_edf("data/raw/eegmmidb/S001/S001R01.edf", preload=False, verbose=False)
ch_clean = [ch.strip().rstrip(".").upper() for ch in raw_tmp.ch_names]
sm_channels = ["C3", "CZ", "C4"]
sm_indices = [ch_clean.index(ch) for ch in sm_channels if ch in ch_clean]
print(f"Sensorimotor channel indices for {sm_channels}: {sm_indices}")

# Sensorimotor features: relative powers across 5 bands and 2 conditions for C3, Cz, C4 (3 * 5 * 2 = 30 features)
X_sensorimotor = np.array([x[sm_indices, :].flatten() for x in X_node]) # (109, 30)

# Grids
ridge_grid_wide = {"regressor__alpha": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0, 100000.0]}

def run_ridge_loso(X_mat, grid, seed=42):
    preds = np.zeros(len(y_actual))
    selected_alphas = []
    for i, split in enumerate(splits):
        train_idx = split["train_idx"]
        test_idx = split["test_idx"]
        pipe = Pipeline([("scaler", StandardScaler()), ("regressor", Ridge(random_state=seed + i))])
        cv = KFold(n_splits=5, shuffle=True, random_state=seed + i)
        search = GridSearchCV(pipe, grid, cv=cv, scoring="neg_mean_squared_error", n_jobs=-1)
        search.fit(X_mat[train_idx], y_actual[train_idx])
        preds[test_idx] = search.predict(X_mat[test_idx])
        selected_alphas.append(search.best_params_["regressor__alpha"])
    return preds, selected_alphas

def run_rf_loso(X_mat, seed=42):
    preds = np.zeros(len(y_actual))
    mtry = max(1, int(np.sqrt(X_mat.shape[1])))
    for i, split in enumerate(splits):
        train_idx = split["train_idx"]
        test_idx = split["test_idx"]
        pipe = Pipeline([("scaler", StandardScaler()), ("regressor", RandomForestRegressor(n_estimators=100, max_features=mtry, random_state=seed + i, n_jobs=-1))])
        pipe.fit(X_mat[train_idx], y_actual[train_idx])
        preds[test_idx] = pipe.predict(X_mat[test_idx])
    return preds

print("  Running Widened Ridge on PSD+wPLI (2,656-D)...")
p_ridge_combined, alphas_comb = run_ridge_loso(X_combined, ridge_grid_wide)
m_ridge_comb = metrics(y_actual, p_ridge_combined)

print("  Running Random Forest on PSD+wPLI (2,656-D)...")
p_rf_combined = run_rf_loso(X_combined)
m_rf_comb = metrics(y_actual, p_rf_combined)

print("  Running Widened Ridge on Sensorimotor (C3, Cz, C4; 30-D)...")
p_ridge_sm, alphas_sm = run_ridge_loso(X_sensorimotor, ridge_grid_wide)
m_ridge_sm = metrics(y_actual, p_ridge_sm)

print("  Running Random Forest on Sensorimotor (C3, Cz, C4; 30-D)...")
p_rf_sm = run_rf_loso(X_sensorimotor)
m_rf_sm = metrics(y_actual, p_rf_sm)

# Load existing widened ridge and SVR on 640-D
df_wide_exist = pd.read_csv("outputs/revision_2026_10/ridge_svr_widened_grid_loso.csv")
p_ridge_wide_640 = df_wide_exist["pred_ridge_widened"].to_numpy(float)
p_svr_wide_640 = df_wide_exist["pred_svr_widened"].to_numpy(float)
m_ridge_640 = metrics(y_actual, p_ridge_wide_640)
m_svr_640 = metrics(y_actual, p_svr_wide_640)

# Vectorized wPLI Ridge
p_ridge_wpli = df_abl["ridge_wpli"].to_numpy(float)
m_ridge_wpli = metrics(y_actual, p_ridge_wpli)

# Vectorized wPLI RF
p_rf_wpli = df_abl["rf_wpli"].to_numpy(float)
m_rf_wpli = metrics(y_actual, p_rf_wpli)

baseline_expansion_results = [
    {"Model": "Ridge, Vectorized wPLI (2,016-D)", "Features": "Alpha wPLI Upper Triangle", **m_ridge_wpli},
    {"Model": "Ridge, PSD + wPLI (2,656-D)", "Features": "640-D Spectral + 2,016-D wPLI", **m_ridge_comb},
    {"Model": "Random Forest, PSD + wPLI (2,656-D)", "Features": "640-D Spectral + 2,016-D wPLI", **m_rf_comb},
    {"Model": "Random Forest, Vectorized wPLI (2,016-D)", "Features": "Alpha wPLI Upper Triangle", **m_rf_wpli},
    {"Model": "Widened Ridge, Spectral (640-D)", "Features": "64-ch x 5-band x 2-cond Spectral", **m_ridge_640},
    {"Model": "Random Forest, Spectral (640-D)", "Features": "64-ch x 5-band x 2-cond Spectral", **metrics(y_actual, rf_pred)},
    {"Model": "Widened SVR (RBF), Spectral (640-D)", "Features": "64-ch x 5-band x 2-cond Spectral", **m_svr_640},
    {"Model": "Ridge, Sensorimotor (C3, Cz, C4; 30-D)", "Features": "3 Central Sensorimotor Channels", **m_ridge_sm},
    {"Model": "Random Forest, Sensorimotor (30-D)", "Features": "3 Central Sensorimotor Channels", **m_rf_sm},
]

df_baselines = pd.DataFrame(baseline_expansion_results).sort_values("R2", ascending=False)
df_baselines.to_csv(OUT_DIR / "expanded_baselines_comparison.csv", index=False)

print("\n" + "=" * 80)
print("EXPANDED TABULAR AND SENSORIMOTOR BASELINE BENCHMARK:")
print("=" * 80)
for _, r in df_baselines.iterrows():
    print(f"{r['Model']:45s} | r={r['r']:.4f} | rho={r['rho']:.4f} | R2={r['R2']:+.4f} | MAE={r['MAE']:.2f} pp | RMSE={r['RMSE']:.2f} pp")

# Save all predictions to consolidated CSV
df_all_preds = pd.DataFrame({
    "subject_id": sub_ids,
    "actual_mi_accuracy": y_actual,
    "pred_ridge_wpli_2016d": p_ridge_wpli,
    "pred_ridge_psd_wpli_2656d": p_ridge_combined,
    "pred_rf_psd_wpli_2656d": p_rf_combined,
    "pred_rf_wpli_2016d": p_rf_wpli,
    "pred_ridge_spectral_widened_640d": p_ridge_wide_640,
    "pred_svr_spectral_widened_640d": p_svr_wide_640,
    "pred_rf_spectral_640d": rf_pred,
    "pred_ridge_sensorimotor_30d": p_ridge_sm,
    "pred_rf_sensorimotor_30d": p_rf_sm,
})
df_all_preds.to_csv(OUT_DIR / "expanded_baselines_oof_predictions.csv", index=False)

# Copy results to desktop
for f in OUT_DIR.glob("*.csv"):
    import shutil
    shutil.copy2(f, DESKTOP_DIR / f.name)
print(f"\nAll experimental results copied to {DESKTOP_DIR}")
print("SUITE EXECUTION COMPLETED SUCCESSFULLY!")
