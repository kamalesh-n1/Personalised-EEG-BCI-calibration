import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

REPO_ROOT = Path(__file__).resolve().parents[1]
CORR_DIR = REPO_ROOT / "outputs" / "final_ieee_access_corrections_2026"
PREV_DIR = REPO_ROOT / "outputs" / "final_ieee_audit_2026"


def test_01_primary_109_subjects():
    oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
    assert len(oof) == 109
    assert oof["subject_id"].nunique() == 109


def test_02_abs300_107_subjects():
    scr = pd.read_csv(PREV_DIR / "artifact_cleaned_abs300_loso_predictions.csv")
    assert len(scr) == 107
    assert scr["subject_id"].nunique() == 107


def test_03_no_duplicate_predictions():
    for p in [
        REPO_ROOT / "LOSO_OOF_predictions.csv",
        REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv",
        REPO_ROOT / "outputs" / "revision_2026_10" / "ablation_oof_predictions.csv",
        PREV_DIR / "artifact_cleaned_abs300_loso_predictions.csv",
        PREV_DIR / "run_grouped_loso_retrained_predictions.csv",
    ]:
        df = pd.read_csv(p)
        assert df["subject_id"].is_unique, f"Duplicate subject_id in {p}"


def test_04_no_missing_or_inf_predictions():
    for p in [
        REPO_ROOT / "LOSO_OOF_predictions.csv",
        REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv",
        PREV_DIR / "artifact_cleaned_abs300_loso_predictions.csv",
        PREV_DIR / "run_grouped_loso_retrained_predictions.csv",
    ]:
        df = pd.read_csv(p)
        num = df.select_dtypes(include=[np.number]).values
        assert not np.isnan(num).any(), f"NaN found in {p}"
        assert not np.isinf(num).any(), f"Inf found in {p}"


def test_05_feature_dimensions():
    rel_cols = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]
    eo = pd.read_csv(REPO_ROOT / "outputs" / "features" / "stage6_s001" / "S001_R01_band_powers.csv", index_col=0)[rel_cols]
    ec = pd.read_csv(REPO_ROOT / "outputs" / "features" / "stage6_s001" / "S001_R02_band_powers.csv", index_col=0)[rel_cols]
    assert eo.shape == (64, 5) and ec.shape == (64, 5)
    w = np.load(REPO_ROOT / "outputs" / "connectivity" / "stage7_s001" / "S001_R01_alpha_wpli.npy")
    assert w.shape == (64, 64)
    assert len(np.triu_indices(64, k=1)[0]) == 2016
    assert 640 + 2016 == 2656


def test_06_target_identity_across_ledgers():
    oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv").set_index("subject_id")
    exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv").set_index("subject_id")
    scr = pd.read_csv(PREV_DIR / "artifact_cleaned_abs300_loso_predictions.csv").set_index("subject_id")
    assert np.allclose(oof["actual_mi_accuracy"], exp["actual_mi_accuracy"], atol=1e-12)
    assert np.allclose(oof.loc[scr.index, "actual_mi_accuracy"], scr["actual_mi_accuracy"], atol=1e-12)


def test_07_subject_ordering():
    oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
    assert oof["subject_id"].tolist() == [f"S{i:03d}" for i in range(1, 110)]


def test_08_09_10_loso_folds_and_no_leakage():
    splits = json.loads((REPO_ROOT / "outputs" / "benchmark" / "loso_splits.json").read_text())
    assert len(splits) == 109
    seen = set()
    for sp in splits:
        tr, te = set(sp["train_idx"]), set(sp["test_idx"])
        assert len(tr) == 108 and len(te) == 1
        assert tr.isdisjoint(te)
        seen |= te
    assert seen == set(range(109))
    # Verify StandardScaler is inside Pipeline in evaluator
    ev_src = (REPO_ROOT / "src" / "baselines" / "models.py").read_text()
    assert 'Pipeline([("scaler", StandardScaler()), ("regressor", reg)])' in ev_src


def test_11_configs_valid():
    c_exp = yaml.safe_load((REPO_ROOT / "configs" / "expanded_baselines_v1.yaml").read_text())
    assert max(c_exp["hyperparameter_grids"]["ridge_widened"]["alpha"]) == 100000.0
    c_s7 = yaml.safe_load((REPO_ROOT / "configs" / "stage7_functional_connectivity.yaml").read_text())
    assert c_s7["bands"]["alpha"] == [8.0, 13.0]


def test_12_reproduce_ridge_s001():
    oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
    wide = pd.read_csv(REPO_ROOT / "outputs" / "revision_2026_10" / "ridge_svr_widened_grid_loso.csv")
    splits = json.loads((REPO_ROOT / "outputs" / "benchmark" / "loso_splits.json").read_text())
    rel_cols = ["delta_rel", "theta_rel", "alpha_rel", "beta_rel", "gamma_rel"]
    X640 = []
    for i in range(1, 110):
        s = f"S{i:03d}"
        eo = pd.read_csv(REPO_ROOT / "outputs" / "features" / f"stage6_{s.lower()}" / f"{s}_R01_band_powers.csv", index_col=0)[rel_cols].values.flatten()
        ec = pd.read_csv(REPO_ROOT / "outputs" / "features" / f"stage6_{s.lower()}" / f"{s}_R02_band_powers.csv", index_col=0)[rel_cols].values.flatten()
        X640.append(np.concatenate([eo, ec]))
    X640 = np.array(X640)
    y = oof["actual_mi_accuracy"].to_numpy(float)
    tr0, te0 = splits[0]["train_idx"], splits[0]["test_idx"]
    p100 = Pipeline([("s", StandardScaler()), ("r", Ridge(alpha=100.0))]).fit(X640[tr0], y[tr0]).predict(X640[te0])[0]
    p1000 = Pipeline([("s", StandardScaler()), ("r", Ridge(alpha=1000.0))]).fit(X640[tr0], y[tr0]).predict(X640[te0])[0]
    assert abs(p100 - oof.loc[0, "pred_ridge_spectral"]) < 1e-10
    assert abs(p1000 - wide.loc[0, "pred_ridge_widened"]) < 1e-10


def test_13_gcn_5seed_summary():
    abl = pd.read_csv(REPO_ROOT / "outputs" / "revision_2026_10" / "ablation_oof_predictions.csv")
    y = abl["actual_mi_accuracy"].to_numpy(float)
    r2s = []
    for s in [42, 100, 2024, 777, 999]:
        p = abl[f"primary_gcn_seed_{s}"].to_numpy(float)
        r2s.append(1.0 - np.sum((y - p) ** 2) / np.sum((y - y.mean()) ** 2))
    assert abs(np.mean(r2s) - 0.10189122) < 1e-4


def test_14_15_bootstrap_and_paired_match():
    m_df = pd.read_csv(CORR_DIR / "FINAL_MODEL_METRICS.csv", keep_default_na=True).set_index("Model_Key")
    ci_df = pd.read_csv(CORR_DIR / "FINAL_MODEL_BOOTSTRAP_CI.csv", keep_default_na=True).set_index("Model_Key")
    assert np.allclose(m_df["R2"], ci_df["R2_point"], atol=1e-10)
    assert np.allclose(m_df["MAE"], ci_df["MAE_point"], atol=1e-10)
    p_df = pd.read_csv(CORR_DIR / "FINAL_PAIRED_COMPARISONS.csv")
    assert len(p_df) >= 15


def test_16_permutation_formula_and_nonzero_p():
    perm = pd.read_csv(CORR_DIR / "FINAL_PERMUTATION_TESTS.csv")
    assert (perm["Corrected_Empirical_p"] > 0.0).all()
    expected = (perm["N_exceedances"] + 1) / (perm["N_perm"] + 1)
    assert np.allclose(perm["Corrected_Empirical_p"], expected, atol=1e-12)


def test_17_quartile_accuracy_and_ordering():
    q = pd.read_csv(CORR_DIR / "FINAL_QUARTILE_ANALYSIS.csv").set_index("Quartile")
    assert q.loc["Q1", "hybrid_mae"] < q.loc["Q1", "mean_mae"]
    assert q.loc["Q2", "hybrid_mae"] < q.loc["Q2", "mean_mae"]
    assert q.loc["Q3", "mean_mae"] < q.loc["Q3", "hybrid_mae"]
    assert q.loc["Q4", "hybrid_mae"] < q.loc["Q4", "mean_mae"]


def test_18_all_9_corrected_figures_exist():
    figs = sorted((CORR_DIR / "figures").glob("figure*.png"))
    assert len(figs) == 9
    for fp in figs:
        assert fp.stat().st_size > 10000


def test_19_claims_provenance_hashes():
    claims_txt = (CORR_DIR / "PERMITTED_AND_PROHIBITED_CLAIMS.md").read_text(encoding="utf-8")
    for fn in [
        "FINAL_MODEL_METRICS.csv",
        "FINAL_MODEL_BOOTSTRAP_CI.csv",
        "FINAL_MATCHED_ARTIFACT_SENSITIVITY.csv",
        "FINAL_QUARTILE_ANALYSIS.csv",
    ]:
        h = hashlib.sha256((CORR_DIR / fn).read_bytes()).hexdigest()
        assert h in claims_txt, f"SHA256 for {fn} missing or stale in PERMITTED_AND_PROHIBITED_CLAIMS.md"


def test_20_mean_baseline_na_correlations():
    m_df = pd.read_csv(CORR_DIR / "FINAL_MODEL_METRICS.csv", keep_default_na=True).set_index("Model_Key")
    ci_df = pd.read_csv(CORR_DIR / "FINAL_MODEL_BOOTSTRAP_CI.csv", keep_default_na=True).set_index("Model_Key")
    rg_df = pd.read_csv(CORR_DIR / "FINAL_RUN_GROUPED_TARGET.csv", keep_default_na=True).set_index("Model")
    assert pd.isna(m_df.loc["Mean_Baseline", "r"])
    assert pd.isna(m_df.loc["Mean_Baseline", "rho"])
    assert pd.isna(m_df.loc["Mean_Baseline", "p"])
    assert np.isfinite(m_df.loc["Mean_Baseline", "R2"])
    assert np.isfinite(m_df.loc["Mean_Baseline", "MAE"])
    assert pd.isna(ci_df.loc["Mean_Baseline", "r_point"])
    assert pd.isna(rg_df.loc["Mean Baseline", "r"])
