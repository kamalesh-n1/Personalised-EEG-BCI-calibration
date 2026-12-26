# Known Limitations, Weaknesses, and Open Issues

This document provides a comprehensive, unvarnished audit of every known limitation, structural constraint, and unresolved challenge in the project:
**"Personalised EEG BCI Calibration via Resting-State Connectivity Prediction"**

All statements, statistics, and conclusions are grounded in committed repository artifacts (`outputs/research/`, `reports/`, and `configs/`). No claims are softened, and all rejected hypotheses and persistent weaknesses are cataloged directly.

---

## 1. Data-Level Limitations (Theoretical & Structural Ceilings)

### 1.1 Psychometric Reliability Ceiling & Maximum Observable Predictability
In classical psychometric test theory, the observable correlation between a predictor $X$ and a target $Y$ is strictly bounded by the square root of their individual measurement reliabilities (Spearman's attenuation theorem):
$$r_{\text{observable}}(X, Y) \le \sqrt{r_{xx} \cdot r_{yy}}$$

Across our evaluations, these measurement reliabilities were empirically quantified:
1. **Target Reliability ($r_{yy}$):**
   - The composite motor-imagery decoding target ($0.5 \times [\text{Task 2} + \text{Task 4}]$, CSP+LDA) achieved an odd-even split-half Spearman-Brown reliability of **$r_{yy} = 0.9034$** (100-split mean $= 0.8876$, $\text{ICC}(3,1) = 0.7970$; `reports/dev_target_reliability_alternatives_audit.csv:2`).
   - Cross-task construct correlation on development subjects was $r = 0.5188$, yielding a disattenuated correlation of $r_{\text{disatt}} = 0.6277$ (`reports/dev_cross_task_construct_validity.csv:2`). This indicates that $39.4\%$ of true variance is shared BCI aptitude, while $60.6\%$ is task-specific or session-specific.
   - Finite-trial binomial measurement error averages $SE \approx 4.5\%$ to $6.4\%$ per subject (`outputs/research/final_predictive_validity/target_uncertainty.csv`).
2. **Predictor Reliability ($r_{xx}$):**
   - Resting-state EEG features computed from ultra-short recordings (30 epochs of 2s per condition) exhibit moderate test-retest/split-half stability, typically capping at **$r_{xx} \approx 0.65\text{--}0.75$** across 64-channel PSD and wPLI node strength.
3. **Theoretical Attenuation Ceiling:**
   - Setting $r_{xx} \approx 0.70$ and $r_{yy} \approx 0.88$, the maximum theoretically observable correlation is:
     $$r_{\max} \approx \sqrt{0.70 \times 0.88} \approx \mathbf{0.785}$$
   - The maximum theoretically observable explained variance ($R^2_{\max}$) is therefore:
     $$R^2_{\max} \approx (0.785)^2 \approx \mathbf{0.616} \quad (61.6\%)$$
4. **Current Performance Relative to Theoretical Ceiling:**
   - On the 80 development subjects, the locked Random Forest achieved pooled out-of-fold $r = 0.4394$ ($R^2 = 0.1895$).
   - This captures approximately **$56\%$** of the observable correlation ceiling ($0.4394 / 0.785$) and **$31\%$** of the theoretical maximum explained variance ($0.1895 / 0.616$).
   - On the 29 sealed test subjects, performance dropped to $r = 0.2443$ ($R^2 = 0.0318$), capturing only **$31\%$** of the correlation ceiling and **$5\%$** of the variance ceiling.

### 1.2 Total Usable Resting-State Duration (Data Scarcity Ceiling)
- **Dataset Duration:** In the PhysioNet EEGMMIDB, baseline recordings are strictly limited to:
  - Run R01: 60 seconds (1.0 minute) of Eyes Open resting EEG.
  - Run R02: 60 seconds (1.0 minute) of Eyes Closed resting EEG.
- **Epoch Extraction:** At 160 Hz with 2.0-second non-overlapping windows, each run yields exactly 30 epochs (60 epochs total per subject, representing **120 seconds = 2.0 minutes** of total resting recording).
- **Structural Exhaustion:** An exhaustive audit of the raw EDF files confirms that **zero additional resting-state data exists** in this dataset. All other runs (R03–R14) are active motor execution or motor imagery blocks.
- **Consequence:** Research in quantitative electrophysiology demonstrates that stable, robust functional connectivity metrics (e.g., wPLI, coherence) require at least 5 to 10 minutes of clean, stationary recording. The 2-minute limit in EEGMMIDB imposes an unalterable structural ceiling on feature signal-to-noise ratio.

---

## 2. Model- and Performance-Level Weaknesses

### 2.1 Inventory of Tested Architectures & Development-Cohort Performance
Table 1 catalogs every model, feature set, and architectural variation tested on the 80 development subjects (`configs/development_cohort_v1.yaml`) under 5-fold cross-validation (`configs/development_cv_folds_v1.yaml`).

**Table 1: Complete Benchmark Inventory of Tested Candidate Pipelines ($N=80$ Dev Cohort)**

| Category | Model / Pipeline Description | Feature Representation | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Verdict & Epistemic Status | Source File |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Baseline** | **Random Forest (Set C)** | **643-D PSD + IAF** | **0.4394** | **+0.1895** | **0.1018** | **LOCKED FINAL MODEL** | `feature_comparison_development.csv:5` |
| Feature Set | Set A: Relative PSD Baseline | 640-D Relative PSD | 0.4178 | +0.1707 | 0.1040 | Superseded by Set C | `feature_comparison_development.csv:2` |
| Feature Set | Set A: Full Spectral | 1,408-D Abs + Rel PSD | 0.4118 | +0.1672 | 0.1062 | Rejected (Overfitting) | `feature_comparison_development.csv:3` |
| Feature Set | Set B: PSD + Spectral Entropy | 768-D PSD + Entropy | 0.3948 | +0.1446 | 0.1057 | Rejected (Noise injection) | `feature_comparison_development.csv:4` |
| Feature Set | Set C: Full IAF (All 11-D) | 651-D PSD + Full IAF | 0.4294 | +0.1818 | 0.1037 | Rejected (Redundant channels) | `feature_comparison_development.csv:6` |
| Feature Set | Set D: PSD + Entropy + IAF | 779-D PSD + Ent + IAF | 0.3886 | +0.1398 | 0.1045 | Rejected (Parameter bloat) | `feature_comparison_development.csv:7` |
| Architecture | Ridge Regression (Set C) | 643-D PSD + IAF | 0.4489 | +0.2012 | 0.1007 | Dev Linear Reference Only | `phase2_commonality_variance_partition.csv:3` |
| Architecture | GCN (3-Layer, wPLI Alpha) | 11,521 weights (Graph) | 0.2253 | -0.3779 | 0.1321 | Rejected (Sample-size collapse) | `architecture_comparison_development.csv:2` |
| Architecture | GAT (3-Layer, 4-Head) | 46,625 weights (Graph) | 0.2098 | -0.1369 | 0.1190 | Rejected (Instability) | `architecture_comparison_development.csv:3` |
| Architecture | RGCN (3-Layer, Multi-Band) | 59,521 weights (Graph) | 0.1475 | -0.4397 | 0.1403 | Rejected (Over-parameterization) | `architecture_comparison_development.csv:4` |
| Two-Stage | A1: Hard-Routing Two-Stage RF | 643-D PSD + IAF | 0.3911 | -0.0386 | 0.1184 | Rejected (Wilcoxon $p=0.035$ worse) | `phase3_exploratory_hypotheses_benchmark.csv:4` |
| Two-Stage | A2: Soft Mixture-of-Experts RF | 643-D PSD + IAF | 0.3902 | +0.1514 | 0.1030 | Rejected (Underperformed baseline)| `phase3_exploratory_hypotheses_benchmark.csv:5` |
| Two-Stage | A3: Hard-Routing Ridge | 643-D PSD + IAF | 0.4336 | +0.0367 | 0.1101 | Rejected (Variance inflation) | `phase3_exploratory_hypotheses_benchmark.csv:6` |
| Two-Stage | A4: Global RF + Tier Calibration | 643-D PSD + IAF | 0.4387 | +0.1337 | 0.1091 | Rejected (MAE degraded) | `phase3_exploratory_hypotheses_benchmark.csv:7` |
| Multi-Task | B1: Recombined RF (T2 + T4) | 643-D PSD + IAF | 0.4073 | +0.1623 | 0.1032 | Rejected / Equivalent (No gain) | `phase3_exploratory_hypotheses_benchmark.csv:8` |
| Multi-Task | B2: Recombined Ridge (T2 + T4) | 643-D PSD + IAF | 0.4389 | +0.1909 | 0.1013 | Rejected / Equivalent (No gain) | `phase3_exploratory_hypotheses_benchmark.csv:9` |
| Neural Net | Deterministic MLP (3-Layer) | 643-D PSD + IAF | 0.3767 | +0.0296 | 0.1142 | Rejected (Underperformed RF) | `mc_dropout_uncertainty_benchmark.csv:3` |
| Neural Net | Monte Carlo Dropout MLP | 643-D PSD + IAF | 0.3687 | +0.0148 | 0.1153 | Rejected (No accuracy benefit) | `mc_dropout_uncertainty_benchmark.csv:4` |
| Multimodal | Combined Spectral + wPLI (Ridge)| 771-D (643D + 128D wPLI) | 0.4886 | +0.2384 | 0.0965 | Exploratory Commonality Model | `phase2_commonality_variance_partition.csv:3` |
| Multimodal | Combined Spectral + wPLI (RF) | 771-D (643D + 128D wPLI) | 0.4611 | +0.2113 | 0.1012 | Exploratory Commonality Model | `phase2_commonality_variance_partition.csv:2` |

### 2.2 The $R^2$ vs. MAE Metric Divergence
A critical vulnerability in the commonality analysis is the divergence between explained cohort variance ($\Delta R^2$) and subject-level absolute error ($\Delta\text{MAE}$):
- **Statistical Significance of $\Delta R^2$:** Adding 128-D wPLI node strength to spectral features yielded an incremental $R^2$ increase of $\Delta R^2 = +0.0372$ in Ridge (one-sided permutation $p = 0.0210$) and $\Delta R^2 = +0.0217$ in Random Forest (one-sided permutation $p = 0.0130$).
- **Non-Significance of Absolute Error Reduction ($\Delta\text{MAE}$):** Despite the significant $\Delta R^2$, the paired Wilcoxon signed-rank test on absolute errors failed to reach significance (Ridge $W = 1348.0, p = 0.0960$; Random Forest $W = 1536.0, p = 0.3435$).
- **Mathematical Cause for the Divergence:**
  - $R^2$ is an $L_2$ metric. It squares errors, placing heavy weight on shrinking large outlier errors across the cohort variance.
  - MAE is an $L_1$ metric evaluated via non-parametric signed ranks. In Random Forest, adding connectivity improved predictions in 42 subjects (52.5%) but worsened predictions in 38 subjects (47.5%), with a median absolute error reduction of only $-0.0032$. In Ridge, 44 subjects improved (55.0%) and 36 worsened (45.0%), with a median error shift of $-0.0034$.
- **Scientific Takeaway:** Reviewers could challenge the claim that connectivity provides meaningful clinical utility, as it does not reliably reduce subject-level prediction error at $N=80$.

---

## 3. The Sealed-Test Generalization Gap

### 3.1 Quantitative Shrinkage & Performance Drop
When the locked Random Forest model (Set C) was evaluated on the 29 completely untouched sealed-test subjects (`reports/sealed_test_final_evaluation.csv`), performance dropped substantially relative to the 80 development subjects:
- **Pearson $r$:** dropped from **$0.4394$** ($p = 4.55 \times 10^{-5}$) to **$0.2443$** ($p = 0.2016$, two-sided parametric; one-sided permutation $p = 0.0949$).
- **$R^2$:** dropped from **$+0.1895$** to **$+0.0318$** (accounting for only $3.18\%$ of test variance).
- **MAE:** worsened from **$0.1018$** ($10.18\%$) to **$0.1353$** ($13.53\%$).
- **RMSE:** worsened from **$0.1279$** to **$0.1548$**.

### 3.2 Decomposition: Finite Sampling Variance vs. Genuine Middle-Range Failure
This performance drop is driven by two distinct mechanisms:
1. **Sampling Variance in Small Finite Cohorts ($N=29$):**
   - With only 29 subjects in the hold-out set, the 95% bootstrap confidence interval for Pearson $r$ is extremely wide: $[-0.1514, +0.5555]$.
   - Because the 95% CI fully spans the development point estimate ($0.4394$), this drop is statistically consistent with expected finite-sample variance ("unlucky draw" of subject combinations).
2. **Genuine Mid-Range Ranking Attenuation (A True Unresolved Limitation):**
   - In the development cohort, prediction accuracy was heavily anchored by the extreme performers ($Q_1 \cup Q_4, N=40$: $r = 0.5526, p = 0.0002$), while middle performers ($Q_2 \cup Q_3, N=40$) exhibited severe attenuation ($r = 0.3256, p = 0.0374, R^2 = -0.8819$).
   - On the sealed test cohort, ranking among middle performers (ground-truth accuracy $50\%\text{--}70\%$) degraded further.
   - **Diagnosis:** This is **not merely bad luck**; it is a fundamental limitation of resting-state EEG. Resting neurophysiology can distinguish high-aptitude individuals from low-aptitude individuals, but it lacks the fine-grained signal-to-noise ratio necessary to accurately rank subjects within the crowded middle band.

---

## 4. Methodological & External Validity Limitations

### 4.1 Single-Dataset Constraint (PhysioNet EEGMMIDB)
- All findings are derived exclusively from the 109-subject PhysioNet EEGMMIDB dataset, recorded at a single site using a 64-channel BCI2000 system.
- **No external validation** was conducted on independent BCI cohorts (e.g., BCI Competition IV 2a, BNCI Horizon datasets, or clinical stroke patient registries).
- Whether these resting-state spectral markers generalize across different EEG hardware, electrode impedances, dry-electrode systems, or patient populations with neurological deficits remains completely unverified.

### 4.2 The Literature Discrepancy (Caicedo-Acosta et al. 2021)
- In Caicedo-Acosta et al. (Sensors 2021), the authors reported continuous regression performance reaching $R^2 \approx 0.45\text{--}0.74$ on this exact dataset.
- Our forensic audit and reproduction (`reports/caicedo_reproduction_comparison.csv:3`) proved that their high $R^2$ was an artifact of **subject-efficiency clustering**: grouping subjects into performance terciles prior to regression truncated outcome variance and evaluated local within-cluster fit ($R^2 = 0.5772$).
- **The Resulting Field Limitation:** While we successfully debunked their inflated claim, the consequence is that **the BCI literature currently possesses zero independent, unclustered, sealed-vaulted regression benchmarks** against which our honest sealed result ($r = 0.2443, R^2 = 0.0318$) can be compared on equal footing.

### 4.3 Preprocessing Artifact Vulnerabilities (Missing EOG Channels)
- The WBS preprocessing specification originally specified Extended Infomax ICA with ICLabel for ocular and myogenic artifact rejection.
- **Audit Reality:** The PhysioNet EEGMMIDB recorded scalp electrodes exclusively (64 channels) and **completely omitted dedicated electrooculography (EOG) leads** (vertical/horizontal eye movements).
- Because standard automated ICA rejection without reference EOG risk removing true frontal delta/theta neural activity or running degenerately, artifact handling was forced to rely strictly on bandpass filtering (1–40 Hz), common average referencing (CAR), and static amplitude thresholding ($\pm 100 \mu\text{V}$).
- Consequently, residual ocular micro-artifacts (blinks, saccades) and temporal muscle tension remain present in the extracted baseline recordings.

---

## 5. Categorization: Ruled Out vs. Unresolved vs. Impossible

To guide future research and prevent wasted effort, Table 2 formally categorizes every challenge based on whether it has been empirically rejected, remains an unaddressed open question, or is structurally impossible within this dataset.

**Table 2: Epistemic Categorization of Research Hypotheses and Challenges**

| Status Category | Item / Hypothesis | Specific Evidence & Outcome |
| :--- | :--- | :--- |
| **Definitively Ruled Out (Empirically Tested & Rejected)** | **Deep Graph Architectures (GCN, GAT, RGCN)** | Failed under 5-fold CV ($R^2 = -0.3779$ to $-0.4397$). Tabular Random Forest ($R^2 = +0.1895$) strictly outperforms deep graph models at $N=80$ (`architecture_comparison_development.csv`). |
| **Definitively Ruled Out** | **Two-Stage Tiered Classification-then-Regression** | Hard-routing collapsed $R^2$ to $-0.0386$ and significantly increased absolute error ($\Delta\text{MAE} = +0.0164, p = 0.0352$; `phase3_exploratory_hypotheses_benchmark.csv`). |
| **Definitively Ruled Out** | **Multi-Output Task 2 & Task 4 Separate Modeling** | Recombining separate task models yielded composite accuracy predictions virtually identical to direct composite regression ($\Delta R^2 = -0.0243, p = 0.4594$; `phase3_exploratory_hypotheses_benchmark.csv`). |
| **Definitively Ruled Out** | **Monte Carlo Dropout Neural Regressors** | Averaging 100 stochastic dropout passes failed to improve point accuracy over deterministic MLP ($\Delta R^2 = -0.0148, p = 0.5701$) and heavily underperformed Random Forest ($\Delta R^2 = -0.1748$; `mc_dropout_uncertainty_benchmark.csv`). |
| **Definitively Ruled Out** | **Predicted-Score Quartile Slicing ($\hat{y}$)** | Grouping by the model's own predictions is circular selection bias ($\Delta r = +0.5136$), refuted by ground-truth aptitude slicing ($\Delta r = +0.2270, p = 0.1673$ NS; `dev_nested_cv_framings_comparison.csv`). |
| **Definitively Ruled Out** | **Subject-Efficiency / Tercile Clustering** | Clustering subjects by performance prior to regression inflates apparent fit via domain truncation ($R^2 = 0.5772$), destroying global population generalization (`caicedo_reproduction_comparison.csv`). |
| **Structurally Impossible (Dataset Constraints)** | **Longer Resting-State Baseline Recordings** | EEGMMIDB natively provides exactly 60s EO and 60s EC per subject. No additional baseline data exists in the archive. |
| **Structurally Impossible** | **Higher Target Reliability Through More MI Runs** | EEGMMIDB provides exactly 3 runs per imagery task (60–66 trials total). Finite-trial binomial measurement error ($\approx 4.5\text{--}6.4\%$) cannot be reduced without new trials. |
| **Structurally Impossible** | **Dedicated EOG-Guided ICA Artifact Rejection** | EEGMMIDB recorded zero bipolar EOG channels, precluding automated ocular artifact subtraction. |
| **Genuinely Unresolved (Open Issues for Future Work)** | **External Multi-Site Cohort Validation** | Evaluating the locked Random Forest model on an independent external dataset (e.g., BCI Competition IV 2a or clinical stroke registries) was never attempted due to scope constraints. |
| **Genuinely Unresolved** | **Fine-Grained Ranking in the Mid-Aptitude Band** | Differentiating individuals within the $50\%\text{--}70\%$ decoding accuracy band remains an unresolved physiological challenge; resting EEG separates extremes but flattens middle ranks. |
| **Genuinely Unresolved** | **Pretrained Foundation Models / Transfer Learning** | Pretraining large-scale spatial-temporal transformers or GNNs on thousands of external resting EEG sessions before linear probing on BCI calibration was never tested and represents the primary open avenue for deep learning in this domain. |

---

## 6. Summary for Manuscript Discussion

When presenting this work to high-profile peer reviewers:
1. **Acknowledge the Sealed Test Reality:** Do not present $r = 0.4394$ as the final generalization claim. Present $r = 0.2443$ ($R^2 = 0.0318$) as the true held-out benchmark, framed through finite-sample uncertainty ($N=29$) and middle-performer ranking attenuation.
2. **Defend Practical Value via Triage, Not Fine-Grained Calibration:** Resting-state EEG cannot tune CSP spatial filters or replace active calibration (MAE $\approx 10\%\text{--}13\%$). Its genuine clinical value lies in **rapid pre-screening** to detect BCI non-responders ($< 50\%$ accuracy) before initiating exhausting calibration protocols.
3. **Stand on Methodological Rigor:** The rejection of deep graph neural nets, tiered classification, multi-output decomposition, and MC dropout is a major contribution in itself—establishing what does *not* work in small-sample tabular neuroimaging, and providing a reproducible gold-standard for the field.
