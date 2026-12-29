"""Shared loading code. Run all scripts from the repository root."""
from pathlib import Path
import numpy as np, pandas as pd

BANDS = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]

def load_target(kind):
    """'primary' = trial-stratified target, 'rungroup' = leave-one-run-out target."""
    if kind == "rungroup":
        d = pd.read_csv("outputs/reviewer_verification_suite/run_grouped_target_sensitivity.csv")
        return dict(zip(d.subject_id, d.comp_run_grouped))
    d = pd.read_csv("LOSO_OOF_predictions.csv")
    return dict(zip(d.subject_id, d.actual_mi_accuracy))

def load_features(feat_dir="outputs/features", conn_dir="outputs/connectivity"):
    """Returns {subject: (node[64,10], W[64,64])}. Subjects lacking either run are skipped."""
    out = {}
    for i in range(1, 110):
        s = f"S{i:03d}"
        fp = [Path(feat_dir) / f"stage6_{s.lower()}" / f"{s}_{r}_band_powers.csv" for r in ("R01", "R02")]
        wp = [Path(conn_dir) / f"stage7_{s.lower()}" / f"{s}_{r}_alpha_wpli.npy" for r in ("R01", "R02")]
        if not all(p.exists() for p in fp + wp):
            continue
        node = np.hstack([pd.read_csv(p, index_col=0)[BANDS].values for p in fp])
        W = 0.5 * (np.load(wp[0]) + np.load(wp[1]))
        out[s] = (node, W)
    if not out:
        raise SystemExit(f"No features found under {feat_dir} and {conn_dir}.")
    print(f"Loaded {len(out)} subjects from {feat_dir}")
    return out

def metrics(y, p):
    y, p = np.asarray(y), np.asarray(p)
    e = p - y
    return dict(r=np.corrcoef(y, p)[0, 1], R2=1 - (e**2).sum() / ((y - y.mean())**2).sum(),
                MAE=100 * np.abs(e).mean(), RMSE=100 * np.sqrt((e**2).mean()))
