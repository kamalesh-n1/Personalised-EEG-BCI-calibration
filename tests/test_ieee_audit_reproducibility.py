import json
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = REPO_ROOT / "outputs" / "final_ieee_audit_2026"


def test_frozen_ledgers_integrity():
    oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
    exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv")
    abl = pd.read_csv(REPO_ROOT / "outputs" / "revision_2026_10" / "ablation_oof_predictions.csv")

    for name, df in [("LOSO_OOF", oof), ("expanded_baselines", exp), ("ablation", abl)]:
        assert len(df) == 109, f"{name} must have 109 subjects"
        assert df["subject_id"].nunique() == 109, f"{name} has duplicate subject_ids"
        assert df["subject_id"].tolist() == [f"S{i:03d}" for i in range(1, 110)], f"{name} subject order mismatch"
        num_cols = df.select_dtypes(include=[np.number]).columns
        assert not np.isnan(df[num_cols].values).any(), f"{name} contains NaNs"
        assert not np.isinf(df[num_cols].values).any(), f"{name} contains Infs"

    assert np.allclose(oof["actual_mi_accuracy"], exp["actual_mi_accuracy"], atol=1e-10)
    assert np.allclose(oof["actual_mi_accuracy"], abl["actual_mi_accuracy"], atol=1e-10)


def test_loso_splits_leak_free():
    splits = json.loads((REPO_ROOT / "outputs" / "benchmark" / "loso_splits.json").read_text())
    assert len(splits) == 109
    seen_test = set()
    for sp in splits:
        tr = set(sp["train_idx"])
        te = set(sp["test_idx"])
        assert len(tr) == 108
        assert len(te) == 1
        assert tr.isdisjoint(te), "Train and test indices overlap in LOSO fold"
        seen_test |= te
    assert seen_test == set(range(109))


def test_connectivity_symmetry_and_bounds():
    w = np.load(REPO_ROOT / "outputs" / "connectivity" / "stage7_s001" / "S001_R01_alpha_wpli.npy")
    assert w.shape == (64, 64)
    assert np.allclose(w, w.T, atol=1e-6), "wPLI matrix must be symmetric"
    assert np.allclose(np.diag(w), 0.0, atol=1e-8), "wPLI diagonal must be zero"
    assert w.min() >= 0.0 and w.max() <= 1.0, "wPLI values must be in [0, 1]"


def test_final_audit_outputs_and_figures_exist():
    required_csvs = [
        "FINAL_MODEL_METRICS.csv",
        "FINAL_MODEL_BOOTSTRAP_CI.csv",
        "FINAL_PAIRED_COMPARISONS.csv",
        "FINAL_SEED_STABILITY.csv",
        "FINAL_QUARTILE_ANALYSIS.csv",
    ]
    for f in required_csvs:
        p = AUDIT_DIR / f
        assert p.exists() and p.stat().st_size > 0, f"Missing or empty {p}"

    fig_dir = AUDIT_DIR / "figures"
    figs = list(fig_dir.glob("figure*.png"))
    assert len(figs) == 9, f"Expected 9 regenerated figures, found {len(figs)}"
    for fp in figs:
        assert fp.stat().st_size > 10000, f"Figure too small/corrupt: {fp}"
