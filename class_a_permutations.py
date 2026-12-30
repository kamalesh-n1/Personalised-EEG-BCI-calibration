"""Table 8, Class A: permute targets against fixed out-of-fold predictions (no refit).
The legacy-ridge Class A row (q95 = -0.270) is unchanged from the original run and is stored in
outputs/revision_2026_10/permutation_results.csv, so it is not recomputed here.
Run from the repository root, with the rerun_*.csv files beside it."""
import numpy as np, pandas as pd

gcn = pd.read_csv("rerun_gcn_primary.csv")
tab = pd.read_csv("rerun_tabular_primary.csv")
assert (gcn.subject_id == tab.subject_id).all()
y = tab.y.values
models = {"Hybrid": (gcn.gcn_seed_42 + tab.rf_spectral).values / 2,
          "Primary GCN": gcn.gcn_seed_42.values,
          "RF spectral": tab.rf_spectral.values}
r2 = lambda t, p: 1 - ((p - t) ** 2).sum() / ((t - t.mean()) ** 2).sum()
rng = np.random.default_rng(142)
perms = [y[rng.permutation(len(y))] for _ in range(1000)]
rows = []
for name, p in models.items():
    obs, null = r2(y, p), np.array([r2(t, p) for t in perms])
    b = int((null >= obs).sum())
    rows.append(dict(model=name, B=1000, obs_R2=obs, null_q95=np.quantile(null, .95), b=b, p=(b + 1) / 1001))
out = pd.DataFrame(rows)
out.to_csv("rerun_class_a_permutations.csv", index=False)
print(out.to_string(index=False))
