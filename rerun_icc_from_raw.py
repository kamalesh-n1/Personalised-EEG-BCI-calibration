"""Task 9: Recompute Task 2 and Task 4 inter-run ICC(3,1) and cross-task correlation
from raw EDF recordings (Decoder D: 8-30 Hz, [0.5, 3.5] s, CSP reg=None, LDA shrinkage='auto'),
matching scripts/run_task_coherent_target_audit.py.
"""
import time
from pathlib import Path
import mne
import numpy as np
import pandas as pd
import scipy.stats as stats
from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import StratifiedKFold

RAW_DIR = Path("data/raw/eegmmidb")


def eval_cv(X, y, runs_arr, run_acc_dict):
    if len(y) < 10 or len(np.unique(y)) < 2:
        for r in run_acc_dict:
            run_acc_dict[r].append(0.50)
        return 0.50
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    preds = np.zeros(len(y), dtype=int)
    for tr, te in skf.split(X, y):
        csp = CSP(n_components=4, reg=None, log=True, norm_trace=False)
        lda = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
        X_tr = csp.fit_transform(X[tr], y[tr])
        X_te = csp.transform(X[te])
        lda.fit(X_tr, y[tr])
        preds[te] = lda.predict(X_te)
    for r in run_acc_dict:
        mask = runs_arr == r
        if np.sum(mask) > 0 and len(np.unique(y[mask])) > 1:
            run_acc_dict[r].append(balanced_accuracy_score(y[mask], preds[mask]))
        else:
            run_acc_dict[r].append(0.50)
    return balanced_accuracy_score(y, preds)


def calc_rel(mat):
    n_subs, k_runs = mat.shape
    sp_corrs, p_corrs = [], []
    for i in range(k_runs):
        for j in range(i + 1, k_runs):
            sp_corrs.append(stats.spearmanr(mat[:, i], mat[:, j])[0])
            p_corrs.append(stats.pearsonr(mat[:, i], mat[:, j])[0])
    grand_mean = np.mean(mat)
    ss_total = np.sum((mat - grand_mean) ** 2)
    ss_sub = k_runs * np.sum((np.mean(mat, axis=1) - grand_mean) ** 2)
    ss_run = n_subs * np.sum((np.mean(mat, axis=0) - grand_mean) ** 2)
    ss_error = ss_total - ss_sub - ss_run
    ms_sub = ss_sub / (n_subs - 1)
    ms_error = ss_error / ((n_subs - 1) * (k_runs - 1))
    icc_3_1 = (ms_sub - ms_error) / (ms_sub + (k_runs - 1) * ms_error)
    return float(np.mean(sp_corrs)), float(np.mean(p_corrs)), float(icc_3_1)


if __name__ == "__main__":
    t0 = time.time()
    subjects = [f"S{i:03d}" for i in range(1, 110)]
    run_accs_t2 = {r: [] for r in ["R04", "R08", "R12"]}
    run_accs_t4 = {r: [] for r in ["R06", "R10", "R14"]}
    t2_accs, t4_accs, comp_accs = [], [], []

    for idx, sub in enumerate(subjects, 1):
        sub_dir = RAW_DIR / sub
        pre_filtered = {}
        for r in ["R04", "R06", "R08", "R10", "R12", "R14"]:
            raw = mne.io.read_raw_edf(sub_dir / f"{sub}{r}.edf", preload=True, verbose=False)
            if raw.info["sfreq"] != 128.0:
                raw.resample(128.0, verbose=False)
            raw.set_eeg_reference("average", projection=False, verbose=False)
            pre_filtered[r] = raw.filter(8.0, 30.0, fir_design="firwin", verbose=False)

        def get_task_epochs(run_list):
            eps_data, labels, run_tags = [], [], []
            for r in run_list:
                raw_filt = pre_filtered[r]
                events, event_id = mne.events_from_annotations(raw_filt, verbose=False)
                t1_t2 = [e for e in events if e[2] in [event_id.get("T1", -1), event_id.get("T2", -2)]]
                if not t1_t2:
                    continue
                t1_t2 = np.array(t1_t2)
                mapping = {event_id["T1"]: 0, event_id["T2"]: 1}
                for e in t1_t2:
                    e[2] = mapping[e[2]]
                ep = mne.Epochs(raw_filt, t1_t2, event_id={"T1": 0, "T2": 1},
                                tmin=0.5, tmax=3.5, baseline=None, preload=True, verbose=False)
                eps_data.append(ep.get_data(copy=True))
                labels.append(ep.events[:, 2])
                run_tags.extend([r] * len(ep))
            return np.concatenate(eps_data, axis=0), np.concatenate(labels, axis=0), np.array(run_tags)

        X2, y2, r2 = get_task_epochs(["R04", "R08", "R12"])
        X4, y4, r4 = get_task_epochs(["R06", "R10", "R14"])
        a2 = eval_cv(X2, y2, r2, run_accs_t2)
        a4 = eval_cv(X4, y4, r4, run_accs_t4)
        t2_accs.append(a2)
        t4_accs.append(a4)
        comp_accs.append(0.5 * (a2 + a4))
        if idx % 25 == 0 or idx == 109:
            print(f"Processed {idx}/109 ({time.time() - t0:.1f}s)", flush=True)

    mat_t2 = np.array([run_accs_t2[r] for r in ["R04", "R08", "R12"]]).T
    mat_t4 = np.array([run_accs_t4[r] for r in ["R06", "R10", "R14"]]).T
    rho_t2, r_t2, icc3_t2 = calc_rel(mat_t2)
    rho_t4, r_t4, icc3_t4 = calc_rel(mat_t4)
    cross_r, cross_p = stats.pearsonr(t2_accs, t4_accs)
    cross_rho, _ = stats.spearmanr(t2_accs, t4_accs)

    oof = pd.read_csv("LOSO_OOF_predictions.csv")
    max_target_diff = float(np.max(np.abs(np.array(comp_accs) - oof["actual_mi_accuracy"].to_numpy(float))))

    res = pd.DataFrame([{
        "N": 109,
        "T2_Mean": float(np.mean(t2_accs)),
        "T2_SD": float(np.std(t2_accs)),
        "T2_ICC_3_1": icc3_t2,
        "T2_InterRun_Spearman": rho_t2,
        "T4_Mean": float(np.mean(t4_accs)),
        "T4_SD": float(np.std(t4_accs)),
        "T4_ICC_3_1": icc3_t4,
        "T4_InterRun_Spearman": rho_t4,
        "CrossTask_Pearson_r": float(cross_r),
        "CrossTask_Pearson_p": float(cross_p),
        "CrossTask_Spearman_rho": float(cross_rho),
        "Composite_Mean": float(np.mean(comp_accs)),
        "Composite_SD": float(np.std(comp_accs)),
        "Max_Diff_vs_LOSO_OOF_Target": max_target_diff,
    }])
    res.to_csv("rerun_icc_reliability.csv", index=False)
    print(res.to_string(index=False))
