"""Task 5: Rerun graph ablations (self-loops only, node-permuted adjacency) with seed 42
using the exact same training loop as rerun_gcn.py.
"""
import numpy as np
import pandas as pd
import torch
from torch_geometric.data import Data
from common import load_features, load_target, metrics
from rerun_gcn import fold, graph


def build_identity_graph(node: np.ndarray, y: float) -> Data:
    src = np.arange(64)
    return Data(
        x=torch.tensor(node, dtype=torch.float32),
        edge_index=torch.tensor(np.vstack([src, src]), dtype=torch.long),
        edge_weight=torch.ones(64, dtype=torch.float32),
        y=torch.tensor([y], dtype=torch.float32),
        num_nodes=64,
    )


def build_permuted_graph(node: np.ndarray, W: np.ndarray, y: float, seed: int) -> Data:
    perm = np.random.RandomState(seed).permutation(64)
    W_perm = W[perm, :][:, perm]
    return graph(node, W_perm, y)


if __name__ == "__main__":
    feats = load_features()
    y = load_target("primary")
    subs = list(feats)

    graphs_id = [build_identity_graph(feats[s][0], y[s]) for s in subs]
    graphs_perm = [build_permuted_graph(feats[s][0], feats[s][1], y[s], seed=42 + i) for i, s in enumerate(subs)]

    out = pd.DataFrame({"subject_id": subs, "y": [y[s] for s in subs]})
    out["gcn_self_loops_seed42"] = [fold(graphs_id, i, 42, 150) for i in range(len(subs))]
    print("self_loops", metrics(out.y, out["gcn_self_loops_seed42"]))

    out["gcn_permuted_seed42"] = [fold(graphs_perm, i, 42, 150) for i in range(len(subs))]
    print("permuted", metrics(out.y, out["gcn_permuted_seed42"]))

    out.to_csv("rerun_graph_ablations.csv", index=False)
