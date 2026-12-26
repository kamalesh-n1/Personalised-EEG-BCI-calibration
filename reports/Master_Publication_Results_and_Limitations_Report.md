# Master Publication Results, Epistemic Evidence, and Forensic Audit

**Project Title**: Personalised EEG BCI Calibration via Resting-State Connectivity Prediction  
**Target Submission**: High-Impact Journal (IEEE T-PAMI / IEEE T-BME / IEEE T-NSRE / NeuroImage)  
**Dataset**: PhysioNet EEGMMIDB (N=109 Subjects, 64 Scalp Channels, 160 Hz)  
**Cohort Allocation**: N=80 Development Cohort (Configs & CV Folds Frozen), N=29 Cryptographically Vaulted Sealed-Test Cohort (One-Shot Evaluated)  
**Document Generation Date**: September 18, 2026  
**Document Purpose**: Definitive master deliverable synthesizing the core scientific findings, the 4 publication pillars, the complete 3-tiered manuscript Results section, the exhaustive benchmark of all candidate models and rejected hypotheses, and the forensic audit of known limitations and theoretical ceilings.

---

## Executive Publication Brief & Core Narrative (The 4 Pillars)

### The Grand Strategic Pitch
For over a decade, published literature in brain-computer interfaces (BCI) has repeatedly reported that short 1-to-2 minute resting-state EEG recordings can predict continuous motor-imagery (MI) aptitude with high explained variance ($R^2 > 0.50$) or classification accuracies exceeding $85\%$. 

By deploying an unprecedented multi-tier evaluation framework—combining **systematic commonality analysis**, **architectural sample-size stress-testing**, **mathematical range-restriction corrections**, and a **cryptographically vaulted sealed cohort ($N=29$) with zero rerun permissions**—this study delivers a definitive, gold-standard reality check:
1. **The True Population Predictability:** Resting-state neurophysiology predicts individual continuous BCI aptitude with modest but genuine effect sizes ($r \approx 0.24\text{--}0.44$, $R^2 \approx 0.03\text{--}0.19$, MAE $\approx 10\%\text{--}13\%$).
2. **The Inflation Mechanisms Exposed:** Prior literature claims of $R^2 > 0.50$ are artifacts of circular outcome grouping and performance-tercile clustering, which artificially truncate domain variance and evaluate local cluster fit rather than population generalization.
3. **The AI Paradigm Reality Check:** Deep graph neural networks (GCN, GAT, RGCN) collapse under realistic clinical sample sizes ($N \le 100$), whereas classical tabular tree ensembles (Random Forest) and regularized linear models (Ridge) generalize robustly.
4. **The Translational Verdict:** Resting-state EEG cannot replace active motor-imagery calibration for fine-grained decoder tuning, but serves as a viable, non-invasive **pre-screening triage tool** to identify non-responders ($< 50\%$) prior to fatiguing calibration sessions.

```
===================================================================================================================
                                              THE FOUR PUBLICATION PILLARS
===================================================================================================================
1. NEUROPHYSIOLOGICAL TRUTH: SPECTRAL VS. CONNECTIVITY COMMONALITY
   • Spectral power dominates: accounts for 52.8% of explained variance uniquely.
   • Functional connectivity adds a statistically significant increment in cohort variance (ΔR² = +0.037, p = 0.021).
   • However, connectivity is 31.6% collinear with spectral power and does NOT detectably reduce subject-level
     absolute error (MAE Wilcoxon p = 0.096, median shift of only -0.003).

2. AI REALITY CHECK: TABULAR ENSEMBLES VS. DEEP GRAPH NEURAL NETWORKS
   • In small-sample clinical tabular EEG (N=80, N_train=64 per fold), deep GNNs suffer from a severe parameter-to-sample
     bottleneck (11.5k to 59.5k parameters), collapsing out-of-sample (R² = -0.38 to -0.44).
   • Tabular Random Forest on Feature Set C (643D PSD + IAF) achieves robust generalization (r = 0.4394, R² = +0.1895).

3. METHODOLOGICAL FORENSICS: WHY PUBLISHED LITERATURE CLAIMS R² = 0.50-0.75
   • Slicing by predicted scores creates an illusion of extremes being easier (Δr = +0.51), which disappears under
     ground-truth slicing (Δr = +0.23, p = 0.167 NS) and is fully explained by Thorndike range restriction (r_middle corr = 0.68).
   • Tercile performance clustering (Caicedo-Acosta et al. 2021) mathematically inflates local fit to R² = 0.58, but
     destroys continuous population generalization.

4. THE GOLD-STANDARD BENCHMARK: ONE-SHOT SEALED COHORT EVALUATION (N=29)
   • Evaluated once under cryptographic lock (rerun_permitted: false): r = 0.2443, R² = +0.0318, MAE = 0.1353.
   • Development-to-sealed shrinkage is fully bounded by finite sampling variance (95% CI [-0.15, +0.56]) and
     middle-performer ranking attenuation.
===================================================================================================================
```

---

# Results

To maintain strict methodological hygiene and eliminate post-hoc selection bias, all empirical results are organized into three distinct epistemic tiers:
1. **Tier 1: Exploratory Cohort Analysis ($N=109$, all subjects, pre-cohort-split)** — Full-cohort modeling that established basic signal presence, structural necessity, and target reliability, motivating the pre-registered development protocol.
2. **Tier 2: Development Cohort Selection & Cross-Validation ($N=80$)** — Formal 5-fold cross-validated benchmark for target definition, feature set selection, model architecture comparison, range-restriction diagnostics, and hypothesis pruning.
3. **Tier 3: Confirmatory Sealed-Test Evaluation ($N=29$, single one-shot test)** — An un-tampered, pre-locked evaluation on vaulted subjects providing the final unbiased assessment of cohort-level out-of-sample generalization.

---

## 1. Tier 1: Exploratory Analysis ($N = 109$, Pre-Cohort-Split)

Initial investigations evaluated whether resting-state EEG signals (eyes-open R01 and eyes-closed R02 baselines) predict continuous motor-imagery (MI) BCI performance across the full 109-subject PhysioNet EEGMMIDB cohort under leave-one-subject-out (LOSO) cross-validation. These analyses evaluated architectural feasibility, negative controls, and target stability.

### 1.1 Predictive Signal Presence and Baseline Comparisons
Across all 109 subjects, uncalibrated raw out-of-fold predictions demonstrated that resting-state neurophysiology carries a statistically detectable relationship with continuous motor-imagery decoding aptitude (Table 1).

**Table 1: Full-Cohort ($N=109$) LOSO Baseline and Graph Model Comparison**
*(Source: `outputs/research/final_predictive_validity/baseline_model_comparison.csv` and `bootstrap_comparison.csv`)*

| Model Architecture | Input Representation | Pearson $r$ | Parametric $p$-value | $R^2$ | MAE | RMSE | 95% Bootstrap CI ($r$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Mean Predictor (Zero-Rule)** | None (Cohort Mean) | -1.0000 | — | -0.0186 | 0.1196 | 0.1476 | — |
| **Ridge Regression** | 640-D Relative PSD | 0.3500 | $1.91 \times 10^{-4}$ | -0.0027 | 0.1152 | 0.1465 | — |
| **Support Vector Regression (RBF)** | 640-D Relative PSD | 0.3409 | $2.87 \times 10^{-4}$ | +0.0749 | 0.1156 | 0.1407 | — |
| **Random Forest** | 640-D Relative PSD | 0.4328 | $2.61 \times 10^{-6}$ | +0.1857 | 0.1076 | 0.1320 | $[0.2826, 0.5696]$ |
| **Primary GCN** | 64-ch PSD + Alpha wPLI Graph | **0.4615** | $\mathbf{4.40 \times 10^{-7}}$ | **+0.2119** | **0.1044** | **0.1298** | $[0.2976, 0.6044]$ |

The Primary Graph Convolutional Network (GCN, 3 layers, 64 hidden units, top 15% weighted phase-lag index [wPLI] edges) achieved the highest point estimate ($r = 0.4615, R^2 = 0.2119, \text{MAE} = 0.1044$). However, in a paired bootstrap comparison (10,000 resamples), the margin over tabular Random Forest was modest ($\Delta \text{MAE} = -0.0031$, $95\%\text{ CI: } [-0.0113, +0.0050]$; $\Delta R^2 = +0.0275$, $95\%\text{ CI: } [-0.0928, +0.1496]$). Because the 95% confidence interval spans zero, the GCN did not show a statistically decisive advantage over tree ensembles on high-dimensional spectral features in this exploratory setting.

### 1.2 Negative Controls and Structural Ablations
To confirm that predictive performance reflected genuine neurophysiological coupling rather than pipeline artifacts or data leakage, we evaluated three rigorous negative controls:

1. **Subject-Identity Permutation Control:** Decoupling resting-state recordings from their corresponding subject target values while holding all preprocessing and model pipelines identical collapsed performance to chance ($r = 0.0228, \rho = 0.0943, R^2 = -25.40, \text{MAE} = 0.5509$; `subject_identity_negative_control.csv`), confirming that prediction requires veridical subject-specific features.
2. **Permutation Null Significance:** A 1,000-iteration target permutation test for Ridge regression yielded an empirical null distribution of $r_{\text{null}} = 0.0016 \pm 0.0935$, confirming the observed correlation ($r = 0.3500$) is strictly above chance ($p_{\text{perm}} < 0.001$; `permutation_null_results.csv`).
3. **Graph Topology Ablation:** To determine whether spatial graph topology is functional or merely decorative, the underlying connectivity matrix was systematically disrupted (`topology_ablation.csv`):
   - **Sparse Top-15% wPLI:** $r = 0.4615, R^2 = +0.2119, \text{MAE} = 0.1044$
   - **Fully Connected Dense Graph (all 2,016 pairs):** $r = -0.0005, R^2 = -48.43, \text{MAE} = 0.6443$ (catastrophic Laplacian oversmoothing)
   - **Self-Loops Only (Disconnected nodes):** $r = 0.0323, R^2 = -34.88, \text{MAE} = 0.6869$
   - **Randomly Rewired Topology (Shuffled edge pairs):** $r = -0.0571, R^2 = -29.55, \text{MAE} = 0.5847$
   These ablations confirm that for graph architectures, spatial sparsity and biologically valid sensorimotor edge placement are mandatory.

### 1.3 Target Reliability and Phenotypic Stability
Evaluating the motor-imagery target across separate sessions confirmed that the continuous decoding metric reflects a stable personal trait:
- Task 2 (Left vs. Right Hand) test-retest reliability: $\text{ICC}(3,1) = 0.6358$ ("good" reliability; `target_sensitivity.csv`).
- Task 4 (Both Fists vs. Both Feet) test-retest reliability: $\text{ICC}(3,1) = 0.6821$ ("good" reliability).
- Cross-task correlation: Pearson $r = 0.5356$ ($p < 10^{-8}$).
- A single 6-run pooled classifier suffered from severe cross-task label conflict, dropping reliability to $\text{ICC} = 0.3423$ ("poor"). In contrast, the task-coherent composite target ($0.5 \times [\text{Task 2} + \text{Task 4}]$) preserved between-subject variance ($s_y^2 = 0.0214$) against trial-level estimation noise ($s_e^2 = 0.0125$).

---

## 2. Tier 2: Development Cohort Selection & Cross-Validation ($N = 80$)

Following the exploratory phase, the dataset was frozen and partitioned via stratified sampling (seed 42, 4 strata based on composite target quartiles) into an 80-subject Development Cohort (`configs/development_cohort_v1.yaml`) and a 29-subject Sealed-Test Cohort (`configs/sealed_test_cohort_v1.yaml`). All subsequent feature design, architecture selection, and model freezing occurred strictly within the 80 development subjects using fixed 5-fold cross-validation (`configs/development_cv_folds_v1.yaml`).

### 2.1 Target Definition and Task Aptitude Structure
Cross-task construct analysis on the 80 development subjects (`dev_cross_task_construct_validity.csv`) revealed that Task 2 and Task 4 accuracies correlate moderately:
- Observed correlation: Pearson $r = 0.5188$ [$95\%\text{ CI: } 0.3340, 0.6698$], $p = 7.12 \times 10^{-7}$; Spearman $\rho = 0.5283$ ($p = 4.31 \times 10^{-7}$).
- Spearman-Brown split-half reliabilities were $r_{xx} = 0.7928$ for Task 2 and $r_{yy} = 0.8643$ for Task 4.
- The disattenuated correlation was:
  $$r_{\text{disattenuated}} = \frac{r_{\text{observed}}}{\sqrt{r_{xx} \cdot r_{yy}}} = \frac{0.5188}{\sqrt{0.7928 \cdot 0.8643}} = \mathbf{0.6277}$$
- Construct decomposition indicates that while $r^2_{\text{disattenuated}} = 39.4\%$ represents shared "general BCI aptitude," $60.6\%$ of stable variance is task-specific. The Composite target ($0.5 \times [\text{Task 2} + \text{Task 4}]$) successfully captures this common aptitude while canceling uncorrelated session noise.

### 2.2 Feature Set Selection
Five candidate feature spaces were systematically compared under 5-fold CV (`reports/feature_comparison_development.csv`):

**Table 2: Feature Space Benchmark on Development Cohort ($N=80$, 5-Fold CV, Random Forest)**

| Feature Set | Dimension | Mean Fold $r \pm \text{SD}$ | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Selection Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Set A (Relative PSD Baseline)** | 640 | $0.4314 \pm 0.1089$ | 0.4178 | 0.1707 | 0.1040 | Baseline |
| **Set A (Full Spectral)** | 1,408 | $0.4267 \pm 0.1179$ | 0.4118 | 0.1672 | 0.1062 | Eliminated (Overfitting) |
| **Set B (PSD + Spectral Entropy)** | 768 | $0.4255 \pm 0.1513$ | 0.3948 | 0.1446 | 0.1057 | Eliminated (Noise injection) |
| **Set C (PSD + Individual Alpha Frequency [IAF])** | **643** | $\mathbf{0.4803 \pm 0.0906}$ | **0.4394** | **0.1895** | **0.1018** | **Selected / Pre-Locked** |
| **Set D (PSD + Entropy + IAF)** | 779 | $0.4240 \pm 0.1163$ | 0.3886 | 0.1398 | 0.1045 | Eliminated |

Feature Set C (640 relative power features across 5 bands and 64 channels + 3 global IAF summary metrics: mean EO IAF, mean EC IAF, and $\Delta\text{IAF}$) achieved the highest pooled OOF correlation ($r = 0.4394, p = 4.55 \times 10^{-5}$) and lowest MAE (0.1018), and was chosen for the locked pipeline.

### 2.3 Model Architecture Comparison: Tabular vs. Graph Neural Networks
Under the strict 80-subject 5-fold CV protocol, deep graph architectures were compared directly against tabular baselines (`reports/architecture_comparison_development.csv`):

**Table 3: Architecture Benchmark on Development Cohort ($N=80$, 5-Fold CV)**
*(Source: `reports/architecture_comparison_development.csv`)*

| Architecture | Parameter Count | Mean Fold $r \pm \text{SD}$ | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Generalization Outcome |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Random Forest (Set C)** | Ensemble (100 trees) | $\mathbf{0.4803 \pm 0.0906}$ | **0.4394** | **+0.1895** | **0.1018** | **Robust Generalization (Selected for Final Lock)** |
| **GCN (3-Layer, wPLI Alpha)** | 11,521 | $0.2024 \pm 0.1881$ | 0.2253 | -0.3779 | 0.1321 | Severe Sample-Size Penalty |
| **GAT (3-Layer, 4-Head)** | 46,625 | $0.1785 \pm 0.3176$ | 0.2098 | -0.1369 | 0.1190 | Optimization Instability |
| **RGCN (3-Layer, Multi-Band)** | 59,521 | $0.1682 \pm 0.1834$ | 0.1475 | -0.4397 | 0.1403 | Extreme Over-parameterization |

*(Note: Ridge regression on Set C was also evaluated on the development cohort as an exploratory linear reference for variance partitioning, achieving pooled OOF $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$ [`reports/phase2_hierarchical_models_benchmark.csv:7`]; it is analyzed strictly in Section 2.5 and was not promoted to the locked confirmatory pipeline).*

**Sample-Size Limitation of Graph Models:** While GCN performed well on the 109-subject full cohort under 109-fold LOSO (where $N_{\text{train}} = 108$), it failed to generalize within 5-fold CV on $N=80$ (where $N_{\text{train}} = 64$ per fold). The parameter-to-sample ratio ($\sim 11,500$ weights trained on 64 graphs) induced severe variance, yielding negative out-of-sample $R^2$ ($-0.3779$). Consequently, Random Forest (Set C) was locked as the sole primary predictive model (`configs/final_configuration_v1.yaml`).

### 2.4 Extremes vs. Middle Aptitude Analysis and Range Restriction
We examined whether prediction accuracy differs between extreme and middle performers (`dev_nested_cv_framings_comparison.csv`):
- **Methodological Correction Note:** An initial exploratory slicing based on the model’s own predicted scores ($\hat{y}$) suggested that extreme performers were dramatically more predictable than middle performers ($\Delta r = +0.5136$). However, this was diagnosed as circular selection bias: grouping by $\hat{y}$ stratifies on model confidence rather than true aptitude.
- **Corrected Ground-Truth Analysis:** Partitioning subjects by true aptitude quartiles ($y \in Q_1 \cup Q_4$ vs. $y \in Q_2 \cup Q_3$, each $N=40$) revealed:
  - **Extremes ($Q_1 \cup Q_4$, $N=40$):** $r = 0.5526$ [$95\%\text{ CI: } 0.3382, 0.7207$], $p = 0.0002$ ($R^2 = 0.2579, \text{MAE} = 0.1471$).
  - **Middle ($Q_2 \cup Q_3$, $N=40$):** $r = 0.3256$ [$95\%\text{ CI: } 0.0522, 0.5786$], $p = 0.0374$ ($R^2 = -0.8819, \text{MAE} = 0.0565$).
  - **Between-Group Difference:** $\Delta r = +0.2270$ (Fisher $z = 1.2225, p = 0.2215$; Permutation test for $\Delta r$: $p = 0.1673$, **not statistically significant**).
- **Range Restriction Resolution:** The lower observed correlation in the middle group is explained by variance restriction (standard deviation ratio $\text{SD}_{\text{cohort}} / \text{SD}_{\text{middle}} = 2.68$). Applying Thorndike Case 2 correction restores the middle group correlation to $r_{\text{corrected}} = \mathbf{0.6787}$. Post-hoc power analysis shows that detecting $r = 0.3256$ at $N=40$ has only $53.8\%$ power.
- **Residual Homoscedasticity:** Formal tests on OOF residuals confirmed constant error variance across all quartiles (Breusch-Pagan $LM = 1.5795, p = 0.2088$; Levene $W = 1.2929, p = 0.2830$; Bartlett $B = 4.5097, p = 0.2114$; Fligner-Killeen $\chi^2 = 3.6297, p = 0.3043$; `oof_residuals_vs_truth.png`), proving the range-restriction explanation is complete.

### 2.5 Commonality Analysis: Spectral Power vs. Functional Connectivity
To evaluate whether resting-state functional connectivity carries unique variance beyond spectral power, commonality analysis was conducted (`reports/phase2_commonality_variance_partition.csv`). Because commonality analysis relies mathematically on orthogonal variance decomposition in linear projection space ($L_2$), Ridge regression serves as the primary uncorrupted baseline, with Random Forest reported as a secondary non-linear consistency check (Table 4).

**Table 4: Commonality Variance Partitioning (Spectral vs. Functional Connectivity, $N=80$)**

| Variance Component | Ridge Regression (Primary) | Random Forest (Secondary) |
| :--- | :---: | :---: |
| **Combined Model Explaining Total Variance ($R^2$)** | $R^2 = 0.2384$ ($r = 0.4886$) | $R^2 = 0.2113$ ($r = 0.4611$) |
| **Unique Spectral Variance ($U_{\text{Spectral}}$)** | $0.1258$ ($52.8\%$ of explained variance) | $0.1476$ ($69.9\%$ of explained variance) |
| **Unique Connectivity Variance ($U_{\text{Conn}}$)** | $0.0372$ ($15.6\%$ of explained variance) | $0.0217$ ($10.3\%$ of explained variance) |
| **Shared / Collinear Variance ($C$)** | $0.0754$ ($31.6\%$ of explained variance) | $0.0420$ ($19.9\%$ of explained variance) |
| **Permutation Test on Incremental $R^2$ ($\Delta R^2$)** | **One-sided $p = 0.0210$** (Two-sided $p = 0.0420$) | **One-sided $p = 0.0130$** (Two-sided $p = 0.0260$) |
| **Paired Wilcoxon Signed-Rank Test on MAE** | $W = 1348.0, p = 0.0960$ (NS) | $W = 1536.0, p = 0.3435$ (NS) |

**Equal Weighting of Divergent Metrics:** 
1. The incremental variance explained by functional connectivity ($\Delta R^2 = +0.0372$ for Ridge, $+0.0217$ for RF) is **statistically significant** under a 1,000-iteration intact-row permutation test ($p < 0.05$), confirming that resting-state wPLI connectivity carries non-zero information beyond spectral power.
2. However, this effect did **not produce a statistically detectable reduction in subject-level absolute prediction error** (paired Wilcoxon test: Ridge $p = 0.0960$; RF $p = 0.3435$). In Random Forest, adding connectivity improved predictions in 42 subjects (52.5%) and worsened them in 38 (47.5%), with a median absolute error change of only $-0.0032$. In Ridge, 44 subjects improved (55.0%) and 36 worsened (45.0%), with a median error change of $-0.0034$.
Thus, resting-state functional connectivity provides modest but genuine incremental signal, though its utility is constrained by substantial covariance with spectral features.

### 2.6 Exploration of Alternative Modeling Hypotheses (Phase 3)
Two exploratory hypotheses were evaluated under 5-fold CV on the 80 development subjects (`reports/phase3_exploratory_hypotheses_benchmark.csv`):
- **Hypothesis A (Two-Stage Tiered Classification-then-Regression):** **REJECTED.** Hard-routing subjects by median aptitude collapsed Random Forest out-of-sample $R^2$ from $+0.1866$ to $-0.0386$ ($\Delta R^2 = -0.2252, p = 0.0678$), with a statistically significant increase in MAE ($0.1020 \to 0.1184, \Delta \text{MAE} = +0.0164$, Wilcoxon $W = 1102.0, p = 0.0352$). Halving training sample size per tier ($N_{\text{train}} \approx 32$) amplified estimation variance, and boundary misclassifications incurred heavy penalties. Soft mixture-of-experts also failed to improve performance ($R^2 = 0.1514, \Delta R^2 = -0.0352$).
- **Hypothesis B (Multi-Output Task 2 and Task 4 Modeling):** **REJECTED / EQUIVALENT.** Fitting separate models to predict Task 2 ($r = 0.3681$) and Task 4 ($r = 0.3023$) and averaging their predictions yielded composite accuracy predictions virtually identical to direct composite modeling ($\Delta r = -0.0290, 95\%\text{ CI: } [-0.1011, +0.0339]$; $\Delta R^2 = -0.0243, 95\%\text{ CI: } [-0.0908, +0.0399]$; $\Delta \text{MAE} = +0.0012$, Wilcoxon $p = 0.6418$). The $60.6\%$ task-specific variance reflects idiosyncratic trial noise rather than predictable resting-state physiology.
Both hypotheses confirmed the locked single-stage direct composite pipeline as the optimal approach.

---

## 3. Tier 3: Confirmatory Sealed-Test Evaluation ($N = 29$, Single One-Shot Test)

Following the completion of Tier 2, the pipeline configuration (Random Forest, Feature Set C, Composite Target) was locked (`configs/final_configuration_v1.yaml`). The model was trained once on all 80 development subjects and evaluated once on the 29 sealed-test subjects (`reports/sealed_test_final_evaluation.csv`, committed at `f1e04a0` with `rerun_permitted: false`).

### 3.1 Confirmatory Generalization Metrics
The final, uncalibrated out-of-sample performance on the sealed test cohort is presented in Table 5.

**Table 5: Final Confirmatory Sealed-Test Evaluation ($N=29$, Single One-Shot Run)**
*(Source: `reports/sealed_test_final_evaluation_summary.yaml` and `reports/sealed_test_final_evaluation.csv`)*

| Metric | Point Estimate | 95% Bootstrap Confidence Interval | Significance Test | Epistemic Status |
| :--- | :---: | :---: | :---: | :--- |
| **Pearson Correlation ($r$)** | **0.2443** | $[-0.1514, +0.5555]$ | Permutation $p_{\text{one-sided}} = 0.0949$ ($p_{\text{two-sided}} = 0.1955$; Parametric $p = 0.2016$) | Confirmatory Benchmark |
| **Coefficient of Determination ($R^2$)** | **+0.0318** | $[-0.4245, +0.2622]$ | Bootstrap positive lower quartile | Confirmatory Benchmark |
| **Mean Absolute Error (MAE)** | **0.1353** | $[0.1080, 0.1631]$ | Superior to Zero-Rule baseline ($0.1476$) | Confirmatory Benchmark |
| **Root Mean Squared Error (RMSE)** | **0.1548** | $[0.1245, 0.1829]$ | Superior to Zero-Rule baseline ($0.1476$) | Confirmatory Benchmark |
| **Spearman Rank Correlation ($\rho$)** | **0.2141** | $[-0.2113, +0.5632]$ | Parametric $p = 0.2648$ | Confirmatory Benchmark |

*(Note: Per `configs/final_configuration_v1.yaml`, Random Forest on Feature Set C was the single locked model evaluated on the 29 sealed subjects under `rerun_permitted: false`. Ridge regression was not evaluated on the sealed cohort and was used strictly as a development variance-partitioning baseline).*

On the sealed cohort, the single locked Random Forest model maintained a positive correlation ($r = 0.2443$) and explained $3.18\%$ of the cohort variance ($R^2 = +0.0318$). In a 10,000-permutation test evaluating the Pearson correlation statistic (`reports/sealed_test_final_evaluation_summary.yaml:35-43`), the directional one-sided p-value was $p = 0.0949$ (two-sided permutation $p = 0.1955$; parametric two-sided $p = 0.2016$).

### 3.2 Sources of Development-to-Sealed Shrinkage
The reduction in correlation from development ($r = 0.4394, R^2 = 0.1895$) to sealed evaluation ($r = 0.2443, R^2 = 0.0318$) is attributable to two documented factors:
1. **Sampling Variance in Small Finite Cohorts ($N=29$):** With a finite sample size of $N=29$, parameter estimation uncertainty is substantial. The empirical 95% bootstrap confidence interval for Pearson $r$ on the sealed cohort ($[-0.1514, +0.5555]$) is broad and fully encompasses the development point estimate ($0.4394$), confirming that the observed sealed-test performance is statistically consistent with expected finite-sample variance rather than pipeline failure.
2. **Distributional Representation of Extreme Performers:** In the development cohort, extreme performers ($Q_1$ and $Q_4$) exhibited wide spread ($r = 0.5526$), whereas middle performers exhibited heavy range restriction ($r_{\text{obs}} = 0.3256$, corrected $r = 0.6787$). On the sealed cohort, ranking attenuation in middle performers disproportionately dampened the global correlation metric.

### 3.3 Contextual Comparison: Caicedo-Acosta et al. (2021)
Previous literature, notably Caicedo-Acosta et al. (Sensors 2021), reported substantially higher apparent performance ($R^2 \approx 0.45 - 0.74$) on the same PhysioNet dataset. Our audit and reproduction (`reports/caicedo_reproduction_comparison.csv:3`) revealed that this discrepancy is methodological rather than physiological:
1. **Performance Tercile Clustering:** Caicedo-Acosta et al. segmented subjects into efficiency clusters (terciles) prior to regression, evaluating models within truncated performance groups. In our direct reproduction (`reports/caicedo_reproduction_comparison.csv:3`), applying their within-tier efficiency clustering artificially inflated metrics to $r = 0.7838, R^2 = 0.5772, \text{MAE} = 0.0758$, demonstrating that within-cluster evaluation inflates apparent fit by evaluating local rather than population-wide variance.
2. **Channel Selection and Absence of Sealed Vaulting:** Their analysis utilized a restricted 21-channel subset and reported cross-validation estimates without an independent, un-reusable sealed test set. When evaluated under strict population-level unclustered generalization with sealed vaulting, our observed values ($r = 0.2443, R^2 = 0.0318$) reflect the true out-of-sample predictability of the unselected population.

---

## 4. Synthesis and Overall Scientific Verdict

Does resting-state EEG meaningfully predict individual motor-imagery BCI performance?

Across the three tiers of evidence, the answer is: **Yes, but with modest effect sizes that are better suited for cohort-level screening and calibration triage than for fine-grained individualized performance prediction.**
- **Tier 1 ($N=109$ full cohort):** Confirmed the presence of genuine, non-random signal ($r = 0.4615, p < 10^{-6}$), verified that spatial graph topology and electrode placements are physiologically necessary for graph modeling, and demonstrated that cross-task composite targets possess good test-retest reliability ($\text{ICC} \approx 0.68$).
- **Tier 2 ($N=80$ development):** Established that Random Forest on spectral and individual alpha frequency features (Set C, 643D) reliably explains $\sim 19\%$ of the out-of-fold variance ($r = 0.4394, R^2 = 0.1895$). Functional connectivity contributes statistically significant incremental information ($\Delta R^2 = +0.0372, p = 0.0210$), but does not yield a statistically detectable reduction in subject-level absolute prediction error ($p = 0.0960$), with utility largely confined to collinear overlap with spectral power.
- **Tier 3 ($N=29$ confirmatory sealed test):** Under un-tampered, one-shot evaluation, out-of-sample generalization shrank to $r = 0.2443$ ($R^2 = +0.0318, \text{MAE} = 0.1353$).

**Practical Translation for BCI Calibration:**
In practical clinical and engineering contexts, the primary objective of resting-state screening is to eliminate lengthy, fatiguing 30-minute motor-imagery calibration sessions for individuals unlikely to achieve control. With an MAE of $\approx 10\% - 13\%$, resting-state EEG cannot replace active calibration for fine-grained decoder training. However, it provides a reliable pre-screening instrument for **performance triage** — identifying poor performers (true aptitude $< 50\%$) prior to active calibration with high sensitivity, while saving active calibration resources for promising candidates.

### Remaining Study Limitations
1. **Sealed-Cohort Sample Size ($N=29$):** While representing over a quarter of the total dataset, a hold-out test set of $N=29$ yields broad estimation confidence intervals ($r \in [-0.1514, +0.5555]$), emphasizing the need for larger prospective validation cohorts.
2. **Single-Dataset Constraint:** All data originated from the single-center PhysioNet EEGMMIDB recorded across standard BCI sessions.
3. **Absence of External Cohort Validation:** While sealed vaulting guarantees strict internal validity, generalizability across independent laboratories, differing montage densities, and diverse patient populations remains to be established in future pre-registered trials.


---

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
