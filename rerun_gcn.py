"""Items 2 and 3. One training loop, copied from scripts/run_corrected_r04_r14_pipeline.py,
for all five seeds (42 included), the run-grouped target and the screened features.

  python rerun_gcn.py --analysis primary
  python rerun_gcn.py --analysis rungroup
  python rerun_gcn.py --analysis screened      (after make_screened_features.py)
"""
import argparse
import numpy as np, pandas as pd, torch, torch.nn as nn, torch.nn.functional as F
from torch_geometric.data import Data
from torch_geometric.loader import DataLoader
from torch_geometric.nn import GCNConv, global_mean_pool
from common import load_features, load_target, metrics

def graph(node, W, y):
    A = W.copy(); np.fill_diagonal(A, 0.0)
    iu, ju = np.triu_indices(64, k=1)
    top = np.argsort(A[iu, ju])[::-1][:int(round(len(iu) * 0.15))]
    si, sj = iu[top], ju[top]
    for n in np.setdiff1d(np.arange(64), np.concatenate([si, sj])):
        m = int(np.argmax(A[n]))
        si, sj = np.append(si, min(n, m)), np.append(sj, max(n, m))
    src, dst = np.concatenate([si, sj]), np.concatenate([sj, si])
    return Data(x=torch.tensor(node, dtype=torch.float32),
                edge_index=torch.tensor(np.vstack([src, dst]), dtype=torch.long),
                edge_weight=torch.tensor(A[src, dst], dtype=torch.float32),
                y=torch.tensor([y], dtype=torch.float32), num_nodes=64)

class GCN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1, self.conv2, self.conv3 = GCNConv(10, 64), GCNConv(64, 64), GCNConv(64, 64)
        self.head = nn.Linear(64, 1)
    def forward(self, b):
        x = F.dropout(F.relu(self.conv1(b.x, b.edge_index, b.edge_weight)), 0.2, self.training)
        x = F.dropout(F.relu(self.conv2(x, b.edge_index, b.edge_weight)), 0.2, self.training)
        x = F.relu(self.conv3(x, b.edge_index, b.edge_weight))
        return self.head(global_mean_pool(x, b.batch)).view(-1)

def fold(graphs, i, seed, max_epochs):
    pool = graphs[:i] + graphs[i + 1:]
    perm = np.random.RandomState(seed + i).permutation(len(pool))
    val = [pool[k] for k in perm[:11]]
    train = DataLoader([pool[k] for k in perm[11:]], batch_size=16, shuffle=True)
    val_loader = DataLoader(val, batch_size=16)
    torch.manual_seed(seed + i)
    model = GCN()
    opt = torch.optim.AdamW(model.parameters(), lr=0.005, weight_decay=1e-4)
    sch = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode="min", factor=0.5, patience=10, min_lr=1e-5)
    best, weights, wait = float("inf"), None, 0
    for _ in range(max_epochs):
        model.train()
        for b in train:
            opt.zero_grad()
            F.mse_loss(model(b), b.y).backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
        model.eval()
        with torch.no_grad():
            v = sum(F.mse_loss(model(b), b.y).item() * b.num_graphs for b in val_loader) / len(val)
        sch.step(v)
        if v < best:
            best, wait = v, 0
            weights = {k: t.clone() for k, t in model.state_dict().items()}
        else:
            wait += 1
            if wait >= 25:
                break
    model.load_state_dict(weights)
    model.eval()
    with torch.no_grad():
        return model(next(iter(DataLoader([graphs[i]])))).item()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", choices=["primary", "rungroup", "screened"], required=True)
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 100, 2024, 777, 999])
    ap.add_argument("--max-epochs", type=int, default=150)
    a = ap.parse_args()
    dirs = ("outputs/features_screened", "outputs/connectivity_screened") if a.analysis == "screened" else ()
    feats = load_features(*dirs)
    y = load_target("rungroup" if a.analysis == "rungroup" else "primary")
    subs = list(feats)
    graphs = [graph(*feats[s], y[s]) for s in subs]
    out = pd.DataFrame({"subject_id": subs, "y": [y[s] for s in subs]})
    for seed in a.seeds:
        out[f"gcn_seed_{seed}"] = [fold(graphs, i, seed, a.max_epochs) for i in range(len(graphs))]
        out.to_csv(f"rerun_gcn_{a.analysis}.csv", index=False)
        print(seed, metrics(out.y, out[f"gcn_seed_{seed}"]))
