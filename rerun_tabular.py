"""Items 3-5. One forest and one ridge specification for every analysis, plus the two
refit permutation tests on the same 640 features as the observed models.

  python rerun_tabular.py --analysis primary --permutations
  python rerun_tabular.py --analysis rungroup
  python rerun_tabular.py --analysis screened

The forest setting is a NEW declared specification (the frozen one is lost). Fix it before
looking at results, then report it everywhere, including the hybrid.
"""
import argparse
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV, KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from common import load_features, load_target, metrics

GRID = {"ridge__alpha": [10.0**k for k in range(-3, 6)]}  # same grid for every input

def ridge(X, y, i):
    tr = np.arange(len(y)) != i
    g = GridSearchCV(make_pipeline(StandardScaler(), Ridge()), GRID,
                     cv=KFold(5, shuffle=True, random_state=42 + i),
                     scoring="neg_mean_squared_error").fit(X[tr], y[tr])
    return g.predict(X[[i]])[0], g.best_params_["ridge__alpha"]

def forest(X, y, i, trees):
    tr = np.arange(len(y)) != i
    m = RandomForestRegressor(n_estimators=trees, max_features="sqrt", random_state=42 + i)
    return m.fit(X[tr], y[tr]).predict(X[[i]])[0]

def legacy_weights(X, alpha=100.0):
    """Ridge predictions are linear in y at fixed alpha, so pred = H @ y."""
    n = len(X); H = np.zeros((n, n))
    for i in range(n):
        tr = np.arange(n) != i
        sc = StandardScaler().fit(X[tr]); Z, z = sc.transform(X[tr]), sc.transform(X[[i]])[0]
        a = Z @ np.linalg.solve(Z.T @ Z + alpha * np.eye(Z.shape[1]), z)
        H[i, tr] = a - a.mean() + 1 / (n - 1)
    return H

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", choices=["primary", "rungroup", "screened"], required=True)
    ap.add_argument("--permutations", action="store_true")
    ap.add_argument("--trees", type=int, default=100)
    ap.add_argument("--n-ridge-perm", type=int, default=1000)
    ap.add_argument("--n-forest-perm", type=int, default=200)
    a = ap.parse_args()
    dirs = ("outputs/features_screened", "outputs/connectivity_screened") if a.analysis == "screened" else ()
    feats = load_features(*dirs)
    target = load_target("rungroup" if a.analysis == "rungroup" else "primary")
    subs = list(feats)
    y = np.array([target[s] for s in subs]); n = len(y)
    spec = np.array([feats[s][0].ravel() for s in subs])
    wpli = np.array([feats[s][1][np.triu_indices(64, 1)] for s in subs])
    out = pd.DataFrame({"subject_id": subs, "y": y})
    for name, X in [("spectral", spec), ("wpli", wpli), ("combined", np.hstack([spec, wpli]))]:
        res = Parallel(n_jobs=-1)(delayed(ridge)(X, y, i) for i in range(n))
        out[f"ridge_{name}"], out[f"alpha_{name}"] = zip(*res)
        print(name, metrics(y, out[f"ridge_{name}"]), "alphas", out[f"alpha_{name}"].value_counts().to_dict())
    out["rf_spectral"] = Parallel(n_jobs=-1)(delayed(forest)(spec, y, i, a.trees) for i in range(n))
    print("forest", metrics(y, out.rf_spectral))
    out.to_csv(f"rerun_tabular_{a.analysis}.csv", index=False)

    if a.permutations:
        r2 = lambda t, p: 1 - ((p - t)**2).sum() / ((t - t.mean())**2).sum()
        rng = np.random.default_rng(142)
        H = legacy_weights(spec)
        obs = r2(y, H @ y)
        null = np.array([r2(t, H @ t) for t in (y[rng.permutation(n)] for _ in range(a.n_ridge_perm))])
        rows = [("legacy ridge alpha=100 (640)", a.n_ridge_perm, obs, null)]
        ys = [y[rng.permutation(n)] for _ in range(a.n_forest_perm)]
        fnull = Parallel(n_jobs=-1)(delayed(lambda t: r2(t, np.array([forest(spec, t, i, a.trees) for i in range(n)])))(t) for t in ys)
        rows.append(("forest (640)", a.n_forest_perm, r2(y, out.rf_spectral.values), np.array(fnull)))
        t = pd.DataFrame([dict(model=m, B=B, obs_R2=o, null_q95=np.quantile(z, .95), b=int((z >= o).sum()),
                               p=(1 + (z >= o).sum()) / (1 + B)) for m, B, o, z in rows])
        t.to_csv("rerun_permutations.csv", index=False)
        print(t.to_string(index=False))
