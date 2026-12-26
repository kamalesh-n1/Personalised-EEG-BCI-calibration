from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

REPO_ROOT = Path(__file__).resolve().parents[2]
CORR_DIR = Path(__file__).resolve().parent
FIG_DIR = CORR_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

oof = pd.read_csv(REPO_ROOT / "LOSO_OOF_predictions.csv")
exp = pd.read_csv(REPO_ROOT / "outputs" / "reviewer_verification_suite" / "verified_expanded_baselines_loso.csv")
df_ci = pd.read_csv(CORR_DIR / "FINAL_MODEL_BOOTSTRAP_CI.csv")
df_q = pd.read_csv(CORR_DIR / "FINAL_QUARTILE_ANALYSIS.csv")
df_t2 = pd.read_csv(REPO_ROOT / "outputs" / "research" / "refined_target_audit" / "task_coherent_OOF" / "oof_t2_decoder_d.csv")
df_t4 = pd.read_csv(REPO_ROOT / "outputs" / "research" / "refined_target_audit" / "task_coherent_OOF" / "oof_t4_decoder_d.csv")

y = oof["actual_mi_accuracy"].to_numpy(float) * 100.0
p_comb = exp["pred_ridge_psd_wpli_2656d"].to_numpy(float) * 100.0
p_wpli = exp["pred_ridge_wpli_2016d"].to_numpy(float) * 100.0
p_hyb = oof["pred_gcn_rf_hybrid"].to_numpy(float) * 100.0
p_gcn = oof["pred_base_gcn_alpha"].to_numpy(float) * 100.0
p_mean = ((oof["actual_mi_accuracy"].sum() - oof["actual_mi_accuracy"]) / 108.0).to_numpy(float) * 100.0

def draw_box(ax, x, y0, w, h, title, body, fc="#eef4fa", ec="#1f4e78"):
    box = mpatches.FancyBboxPatch((x, y0), w, h, boxstyle="round,pad=0.12", facecolor=fc, edgecolor=ec, linewidth=1.4)
    ax.add_patch(box)
    ax.text(x + w/2, y0 + h - 0.22, title, ha="center", va="top", fontsize=9.0, fontweight="bold", color=ec)
    ax.text(x + w/2, y0 + h - 0.50, body, ha="center", va="top", fontsize=7.8, color="#222222")

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"))

# ---------------------------------------------------------------------------
# FIGURE 1: OVERALL FRAMEWORK
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 6.2))
ax.set_xlim(0, 12); ax.set_ylim(0, 6.2); ax.axis("off")
ax.text(6.0, 5.95, "PhysioNet EEGMMIDB (N = 109 Subjects, 64 Channels, 160 Hz -> 128 Hz)", ha="center", va="top", fontsize=11, fontweight="bold", color="#0b3c5d")
draw_box(ax, 0.3, 3.3, 3.4, 2.15, "Resting-State Branch (R01 EO + R02 EC)",
         "1. 1-40 Hz Zero-Phase FIR Bandpass\n2. 50 & 60 Hz Notch + CAR + Resample (128 Hz)\n3. FastICA (n=15; 0 ocular ICs removed, no EOG ch.)\n4. Primary (N=109): No amplitude rejection (reject=None)\n5. Sensitivity (N=107): |x| <= 300 uV screening", fc="#edf7ed", ec="#2e6f40")
draw_box(ax, 0.3, 0.5, 3.4, 2.15, "Motor-Imagery Target Branch (R04-R14)",
         "Task 2 (R04, R08, R12): L vs R Fist (~45 trials)\nTask 4 (R06, R10, R14): Fists vs Feet (~45 trials)\nTotal ~90 trials/subj; Execution runs excluded\n8-30 Hz FIR, +0.5 to +3.5s, 4 CSP + Shrinkage LDA\n5-Fold Stratified CV & 3-Fold Run-Grouped Sens.", fc="#fff4e6", ec="#9c4221")
draw_box(ax, 4.3, 3.3, 3.4, 2.15, "Features & Connectivity Extraction",
         "Welch PSD (1-40 Hz): 5 bands x 64 ch x 2 cond\n-> 640-D Relative Spectral Node Features\nAlpha wPLI (8-13 Hz, 4th-order Butterworth\n+ Hilbert analytic, pooled across epoch samples)\n-> 64x64 Matrix (2,016-D) & Top-15% Graph", fc="#eef4fa", ec="#1f4e78")
draw_box(ax, 4.3, 0.5, 3.4, 2.15, "Composite Target & Reliability",
         "y = 0.5 * (BA_Task2 + BA_Task4)\nMean = 63.86%, SD = 14.69%\nSplit-Half SB = 0.8876 (N = 80 Dev Cohort)\nInter-Run ICC(3,1): 0.6358 (T2), 0.6821 (T4) [N=109]\nCross-Task r = 0.5356 (N = 109)", fc="#f3e8ff", ec="#5b21b6")
draw_box(ax, 8.3, 1.35, 3.4, 3.7, "Retrospective 109-LOSO Benchmark\n(Post-80/29 Sealed Test r = 0.2443)",
         "Fold-Internal Scaling & Inner HPO:\n- Ridge PSD+wPLI (2,656-D): R2=+0.3457, r=0.5906\n- Ridge wPLI (2,016-D): R2=+0.2706, r=0.5230\n- Hybrid (GCN+RF, s42): R2=+0.2221, r=0.4716\n- Primary GCN (seed 42): R2=+0.2119, r=0.4615\n- Primary GCN (5-seed): R2=+0.1019 +/- 0.0694\n- Widened Ridge (640-D): R2=+0.1899, r=0.4378\n- Random Forest (640-D): R2=+0.1857, r=0.4328", fc="#f8fafc", ec="#0b3c5d")
arrow(ax, 3.7, 4.35, 4.3, 4.35); arrow(ax, 3.7, 1.55, 4.3, 1.55)
arrow(ax, 7.7, 4.35, 8.3, 3.7); arrow(ax, 7.7, 1.55, 8.3, 2.4)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure1_overall_framework.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 2: TARGET VALIDITY AND RELIABILITY (EXACT N=80 VS N=109)
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
t2p = df_t2["true_target"].to_numpy(float) * 100.0
t4p = df_t4["true_target"].to_numpy(float) * 100.0
axes[0].scatter(t2p, t4p, alpha=0.75, color="#1f4e78", edgecolor="white", s=40)
m, b = np.polyfit(t2p, t4p, 1)
xs = np.linspace(30, 100, 100)
axes[0].plot(xs, m*xs + b, color="#c53030", lw=1.8, label="OLS fit (r = 0.5356, p = 1.96e-9, N = 109)")
axes[0].plot([30, 100], [30, 100], "--", color="#666666", lw=1.0, label="Identity")
axes[0].set_xlabel("Task 2 Balanced Accuracy: L vs R Fist (%)")
axes[0].set_ylabel("Task 4 Balanced Accuracy: Fists vs Feet (%)")
axes[0].set_title("A. Cross-Task Construct Validity (N = 109)")
axes[0].legend(frameon=False, loc="lower right")
axes[0].set_xlim(30, 102); axes[0].set_ylim(30, 102)

labels_rel = ["Split-Half SB\n(N = 80 Dev)", "T2 ICC(3,1)\n(N = 109)", "T4 ICC(3,1)\n(N = 109)", "Cross-Task r\n(N = 109)", "Trial vs Run-Grp r\n(N = 109)"]
vals_rel = [0.8876, 0.6358, 0.6821, 0.5356, 0.9228]
cols_rel = ["#2b6cb0", "#4c51bf", "#4c51bf", "#718096", "#2f855a"]
bars = axes[1].bar(labels_rel, vals_rel, color=cols_rel, width=0.58)
for bar, v in zip(bars, vals_rel):
    axes[1].text(bar.get_x() + bar.get_width()/2, v + 0.02, f"{v:.4f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
axes[1].set_ylim(0, 1.06); axes[1].set_ylabel("Reliability / Agreement Metric")
axes[1].set_title("B. Target Reliability by Exact Cohort Size")
axes[1].tick_params(axis="x", rotation=15)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure2_target_validity_reliability.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 3: CORRECTED LOSO PROTOCOL FOR RETROSPECTIVE EXPLORATORY BENCHMARKING
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11.5, 5.2))
ax.set_xlim(0, 11.5); ax.set_ylim(0, 5.2); ax.axis("off")
ax.text(5.75, 5.0, "109-Subject LOSO Evaluation Protocol for Retrospective Exploratory Benchmarking", ha="center", va="top", fontsize=11, fontweight="bold", color="#0b3c5d")
draw_box(ax, 0.3, 1.5, 2.3, 2.5, "1. Outer Subject-Held-Out\nSplit (i = 1 ... 109)", "Test Subject: 1 (held out)\nTraining Pool: 108 subjects\n\nNo test-subject data used in\nscaling, HPO, or model fitting", fc="#fff5f5", ec="#9b1c1c")
draw_box(ax, 3.1, 2.7, 3.7, 1.45, "2-3. Inner Training-Fold Preprocessing & HPO", "StandardScaler fit strictly on 108 training subjects\nInner 5-Fold CV GridSearchCV (Ridge / SVR):\n- Ridge alpha in [1e-3 ... 1e5]; SVR C in [1e-2 ... 1e3]", fc="#eef4fa", ec="#1f4e78")
draw_box(ax, 3.1, 0.9, 3.7, 1.55, "3-4. GCN Fold-Internal Training (97 / 11 Split)", "Random 97 train / 11 early-stop val split (seed+i)\nAdamW (lr = 5e-3, wd = 1e-4), ReduceLROnPlateau\nEarly Stopping: patience = 25, max_epochs = 150", fc="#edf7ed", ec="#2e6f40")
draw_box(ax, 7.4, 1.5, 3.7, 2.5, "5. Held-Out Prediction & Evaluation", "Predict single held-out subject i\nCollect 109 OOF predictions (no outer refit)\nEvaluate r, rho, R2, MAE, RMSE\n10,000-Resample Paired Bootstrap (Seed 0)", fc="#f8fafc", ec="#0b3c5d")
draw_box(ax, 0.3, 0.1, 10.8, 0.65, "6. Full-Cohort Retrospective Development Context (Not Nested)",
         "Architecture, top-15% wPLI graph topology, grid widening, and seed-42 selection were informed by 109-LOSO results after the locked 80/29 sealed RF test (r = 0.2443).", fc="#fffbeb", ec="#b45309")
arrow(ax, 2.6, 3.2, 3.1, 3.4); arrow(ax, 2.6, 2.2, 3.1, 1.7)
arrow(ax, 6.8, 3.4, 7.4, 3.1); arrow(ax, 6.8, 1.7, 7.4, 2.3)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure3_loso_validation_protocol.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 4: PREDICTED VS OBSERVED SCATTER
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(10.5, 9.2))
panels = [
    ("Ridge, PSD + wPLI (2,656-D)", p_comb, "#0b3c5d"),
    ("Ridge, Vectorized wPLI (2,016-D)", p_wpli, "#2b6cb0"),
    ("Hybrid Ensemble (GCN + RF, seed 42)", p_hyb, "#2e6f40"),
    ("Primary GCN (seed 42)", p_gcn, "#9c4221"),
]
for ax, (title, pred, col) in zip(axes.flat, panels):
    r = np.corrcoef(y, pred)[0, 1]
    r2 = 1.0 - np.sum((y - pred)**2) / np.sum((y - y.mean())**2)
    mae = np.mean(np.abs(y - pred))
    slope, intercept = np.polyfit(y, pred, 1)
    ax.scatter(y, pred, alpha=0.75, color=col, edgecolor="white", s=38)
    xs = np.linspace(30, 100, 100)
    ax.plot(xs, xs, "--", color="#555555", lw=1.0, label="Identity (y = x)")
    ax.plot(xs, slope*xs + intercept, color="#c53030", lw=1.8, label=f"Fit: {slope:.2f}x + {intercept:.1f}")
    ax.set_title(f"{title}\nr = {r:.4f}, R² = {r2:+.4f}, MAE = {mae:.2f} pp")
    ax.set_xlabel("Observed Composite MI Accuracy (%)")
    ax.set_ylabel("Predicted Composite MI Accuracy (%)")
    ax.set_xlim(30, 102); ax.set_ylim(30, 102)
    ax.legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig(FIG_DIR / "figure4_predicted_vs_observed_scatter.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 5: MODEL COMPARISON LOSO (MEAN BASELINE R2 & MAE ONLY, NO r)
# ---------------------------------------------------------------------------
order_keys = [
    "Ridge_PSD_wPLI_2656D", "Ridge_wPLI_2016D", "Hybrid_Ensemble_seed42",
    "GCN_Ensemble_seed42", "Primary_GCN_seed42", "Refined_ResGCN_seed42",
    "Ridge_Sensorimotor_30D", "Widened_Ridge_640D", "Random_Forest_640D",
    "Widened_SVR_640D", "Mean_Baseline"
]
sub_ci = df_ci.set_index("Model_Key").loc[order_keys]
fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.5))
y_pos = np.arange(len(order_keys))[::-1]
names_short = [
    "Ridge PSD+wPLI (2,656-D)", "Ridge wPLI (2,016-D)", "Hybrid Ensemble (s42)",
    "GCN Ensemble (s42)", "Primary GCN (s42)", "Refined ResGCN (s42)",
    "Ridge Sensorimotor (30-D)", "Widened Ridge (640-D)", "Random Forest (640-D)",
    "Widened SVR (640-D)", "Mean Baseline (r=NA)"
]
r2_pts = sub_ci["R2_point"].values
r2_err_lo = np.maximum(0.0, r2_pts - sub_ci["R2_ci_lo"].values)
r2_err_hi = np.maximum(0.0, sub_ci["R2_ci_hi"].values - r2_pts)
mae_pts = sub_ci["MAE_point"].values
mae_err_lo = np.maximum(0.0, mae_pts - sub_ci["MAE_ci_lo"].values)
mae_err_hi = np.maximum(0.0, sub_ci["MAE_ci_hi"].values - mae_pts)
cols_bar = ["#0b3c5d", "#2b6cb0", "#2e6f40", "#38a169", "#9c4221", "#dd6b20", "#4a5568", "#718096", "#805ad5", "#b7791f", "#a0aec0"]

axes[0].barh(y_pos, r2_pts, xerr=[r2_err_lo, r2_err_hi], color=cols_bar, capsize=3, height=0.65)
axes[0].axvline(0.0, color="#333333", lw=1.0, ls="--")
axes[0].set_yticks(y_pos); axes[0].set_yticklabels(names_short)
axes[0].set_xlabel("Out-of-Fold R² (95% Bootstrap CI, B = 10,000)")
axes[0].set_title("A. Variance Explained (R²)")

axes[1].barh(y_pos, mae_pts, xerr=[mae_err_lo, mae_err_hi], color=cols_bar, capsize=3, height=0.65)
axes[1].set_yticks(y_pos); axes[1].set_yticklabels([""]*len(names_short))
axes[1].set_xlabel("Out-of-Fold MAE in pp (95% Bootstrap CI)")
axes[1].set_title("B. Mean Absolute Error (pp)")
axes[1].set_xlim(6, 15)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure5_model_comparison_loso.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 6: RESIDUAL DISTRIBUTION DIAGNOSTICS
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
res_comb = p_comb - y
res_hyb = p_hyb - y
axes[0].hist(res_comb, bins=18, alpha=0.6, color="#0b3c5d", label=f"Ridge PSD+wPLI (SD={res_comb.std():.2f} pp)")
axes[0].hist(res_hyb, bins=18, alpha=0.5, color="#2e6f40", label=f"Hybrid (SD={res_hyb.std():.2f} pp)")
axes[0].axvline(0, color="#c53030", ls="--", lw=1.2)
axes[0].set_xlabel("Prediction Error (Predicted - Observed, pp)")
axes[0].set_ylabel("Subject Count")
axes[0].set_title("A. Residual Histogram (N = 109)")
axes[0].legend(frameon=False)

axes[1].scatter(y, res_comb, alpha=0.75, color="#0b3c5d", label="Ridge PSD+wPLI", s=34)
axes[1].scatter(y, res_hyb, alpha=0.55, color="#2e6f40", label="Hybrid Ensemble", s=34, marker="^")
axes[1].axhline(0, color="#c53030", ls="--", lw=1.2)
axes[1].set_xlabel("Observed Composite MI Accuracy (%)")
axes[1].set_ylabel("Residual (Predicted - Observed, pp)")
axes[1].set_title("B. Regression-to-the-Mean Bias Across Target Range")
axes[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure6_residual_distribution_diagnostics.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 7: CALIBRATION AND ERROR BY QUARTILE (EXACT CSV VALUES)
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6))
x_q = np.arange(4); w = 0.25
axes[0].bar(x_q - w, df_q["psd_wpli_ridge_mae"], width=w, label="Ridge PSD+wPLI", color="#0b3c5d")
axes[0].bar(x_q, df_q["hybrid_mae"], width=w, label="Hybrid Ensemble", color="#2e6f40")
axes[0].bar(x_q + w, df_q["mean_mae"], width=w, label="Mean Baseline", color="#a0aec0")
for i in range(4):
    axes[0].text(x_q[i], df_q["hybrid_mae"].iloc[i] + 0.3, f"{df_q['hybrid_mae'].iloc[i]:.2f}", ha="center", va="bottom", fontsize=7.5)
    axes[0].text(x_q[i] + w, df_q["mean_mae"].iloc[i] + 0.3, f"{df_q['mean_mae'].iloc[i]:.2f}", ha="center", va="bottom", fontsize=7.5)
axes[0].set_xticks(x_q); axes[0].set_xticklabels(["Q1\n(34-52%)", "Q2\n(52-61%)", "Q3\n(61-72%)", "Q4\n(72-99%)"])
axes[0].set_ylabel("Mean Absolute Error (pp)")
axes[0].set_title("A. MAE by Observed Quartile (Hybrid < Mean in Q1, Q2, Q4)")
axes[0].legend(frameon=False)

axes[1].bar(x_q - w, df_q["psd_wpli_ridge_bias"], width=w, label="Ridge PSD+wPLI", color="#0b3c5d")
axes[1].bar(x_q, df_q["hybrid_bias"], width=w, label="Hybrid Ensemble", color="#2e6f40")
axes[1].bar(x_q + w, df_q["mean_bias"], width=w, label="Mean Baseline", color="#a0aec0")
for i in range(4):
    v = df_q["hybrid_bias"].iloc[i]
    axes[1].text(x_q[i], v + (0.6 if v >= 0 else -1.5), f"{v:+.1f}", ha="center", va="bottom", fontsize=7.5)
axes[1].axhline(0, color="#333333", lw=1.0)
axes[1].set_xticks(x_q); axes[1].set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
axes[1].set_ylabel("Mean Bias (Predicted - Observed, pp)")
axes[1].set_title("B. Quartile Bias (Compression Toward Cohort Mean)")
axes[1].legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure7_calibration_and_error_by_quartile.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 8: GRAPH ABLATION & NEGATIVE CONTROLS
# ---------------------------------------------------------------------------
labels_abl = ["Ridge PSD+wPLI\n(2,656-D)", "Ridge wPLI\n(2,016-D)", "Primary GCN\n(seed 42)", "RF wPLI\n(2,016-D)", "GCN Identity\nAdj.", "GCN Shuffled\nAdj.", "GCN 5-Seed\nMean", "Node MLP\n(No Graph)"]
r2_abl = [0.3457, 0.2706, 0.2119, 0.2036, 0.1723, 0.1617, 0.1019, -0.2281]
cols_abl = ["#0b3c5d", "#2b6cb0", "#9c4221", "#4c51bf", "#718096", "#a0aec0", "#dd6b20", "#c53030"]
fig, ax = plt.subplots(figsize=(10.5, 4.6))
bars = ax.bar(labels_abl, r2_abl, color=cols_abl, width=0.58)
ax.axhline(0, color="#333333", lw=1.0)
for bar, v in zip(bars, r2_abl):
    ax.text(bar.get_x() + bar.get_width()/2, v + (0.015 if v >= 0 else -0.035), f"{v:+.4f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax.set_ylabel("Out-of-Fold R² (109-Subject LOSO)")
ax.set_title("Graph Topology Ablation vs. Vectorized Connectivity Models")
ax.set_ylim(-0.32, 0.42); ax.tick_params(axis="x", rotation=15)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure8_graph_ablation_negative_controls.png"); plt.close(fig)

# ---------------------------------------------------------------------------
# FIGURE 9: ABSOLUTE ERROR DISTRIBUTION
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9.5, 4.6))
bins = [0, 5, 10, 15, 100]; band_labels = ["<= 5 pp", "5 - 10 pp", "10 - 15 pp", "> 15 pp"]
c_comb = np.histogram(np.abs(y - p_comb), bins=bins)[0] / 109.0 * 100
c_hyb = np.histogram(np.abs(y - p_hyb), bins=bins)[0] / 109.0 * 100
c_mean = np.histogram(np.abs(y - p_mean), bins=bins)[0] / 109.0 * 100
xb = np.arange(4); wb = 0.25
ax.bar(xb - wb, c_comb, width=wb, label="Ridge PSD+wPLI (2,656-D)", color="#0b3c5d")
ax.bar(xb, c_hyb, width=wb, label="Hybrid Ensemble (seed 42)", color="#2e6f40")
ax.bar(xb + wb, c_mean, width=wb, label="Mean Baseline (LOSO)", color="#a0aec0")
for i in range(4):
    ax.text(xb[i] - wb, c_comb[i] + 0.6, f"{c_comb[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
    ax.text(xb[i], c_hyb[i] + 0.6, f"{c_hyb[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
    ax.text(xb[i] + wb, c_mean[i] + 0.6, f"{c_mean[i]:.1f}%", ha="center", va="bottom", fontsize=7.5)
ax.set_xticks(xb); ax.set_xticklabels(band_labels)
ax.set_ylabel("Percentage of Subjects (%, N = 109)")
ax.set_title("Subject-Level Absolute Prediction Error Distribution")
ax.set_ylim(0, 42); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG_DIR / "figure9_absolute_error_distribution.png"); plt.close(fig)

print(f"Regenerated all 9 corrected figures in {FIG_DIR}")
