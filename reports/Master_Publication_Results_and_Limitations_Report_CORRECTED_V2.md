# Master Publication Results, Epistemic Evidence, and Forensic Audit (Corrected V2)

**Project Title**: Personalised EEG BCI Calibration via Resting-State Connectivity Prediction  
**Target Submission**: High-Impact Journal (IEEE Transactions on Neural Systems and Rehabilitation Engineering / IEEE Access / NeuroImage)  
**Dataset**: PhysioNet EEGMMIDB ($N=109$ Subjects, 64 Scalp Channels, 160 Hz)  
**Cohort Allocation**: $N=80$ Development Cohort (Configs & CV Folds Frozen), $N=29$ Cryptographically Vaulted Sealed-Test Cohort (One-Shot Evaluated)  
**Document Generation Date**: September 18, 2026 (Corrected Version 2)  
**Document Purpose**: Definitive master deliverable synthesizing the core scientific findings, the four publication pillars, the complete three-tiered manuscript Results section, the exhaustive benchmark of all candidate models and exploratory hypotheses, and the forensic audit of known limitations and theoretical reference ceilings.

---

## Executive Publication Brief & Core Narrative (The Four Pillars)

### The Grand Strategic Pitch
For over a decade, published literature in brain–computer interfaces (BCIs) has reported that short 1-to-2 minute resting-state EEG recordings can predict continuous motor-imagery (MI) aptitude with substantial explained variance ($R^2 > 0.50$) or classification accuracies exceeding $85\%$. 

By deploying an evaluation framework combining **systematic commonality analysis**, **architectural comparison across tabular and graph models**, **subgroup range-restriction analyses**, and a **cryptographically vaulted sealed cohort ($N=29$) with zero rerun permissions**, this study establishes an evidence-grounded assessment:
1. **The Observed Population Predictability:** Resting-state neurophysiology predicts individual continuous BCI aptitude with modest effect sizes ($r \approx 0.24\text{--}0.44$, $R^2 \approx 0.03\text{--}0.19$, MAE $\approx 10\%\text{--}13\%$).
2. **Methodological Sensitivity in the Literature:** Literature claims of $R^2 > 0.50$ are highly sensitive to performance-based subject stratification (e.g., tercile clustering), which evaluates local subgroup fit rather than population-wide generalization.
3. **Model Evaluation Under Small Sample Regimes:** Graph-based architectures were not competitive with the selected classical baselines under the present sample-size and training regime, whereas classical tabular tree ensembles (Random Forest) and regularized linear models (Ridge) provided robust development benchmarks.
4. **Translational Application:** Resting-state EEG cannot replace active motor-imagery calibration for fine-grained decoder tuning, but provides an empirical basis for **pre-screening triage** to identify potential low-aptitude performers prior to lengthy calibration sessions.

```
===================================================================================================================
                                              THE FOUR PUBLICATION PILLARS
===================================================================================================================
1. NEUROPHYSIOLOGICAL EVIDENCE: SPECTRAL VS. CONNECTIVITY COMMONALITY
   • Spectral power dominates: accounts for 52.8% of explained variance uniquely in linear baseline decomposition.
   • Functional connectivity adds a statistically significant increment in development variance (ΔR² = +0.037, p = 0.021).
   • However, connectivity is 31.6% collinear with spectral power and does NOT detectably reduce subject-level
     absolute error (MAE Wilcoxon p = 0.096, median shift of only -0.003).

2. ARCHITECTURAL EVALUATION: TABULAR ENSEMBLES VS. GRAPH NEURAL NETWORKS
   • In the present small-sample development cohort (N=80, N_train=64 per fold), graph neural networks were not
     competitive with tabular baselines (R² = -0.38 to -0.44). Several factors may contribute to this result,
     including sample-size constraints and training protocols, though the causal source is not isolated.
   • Tabular Random Forest on Feature Set C (643D PSD + IAF) achieved consistent development performance (r = 0.4394, R² = +0.1895).

3. METHODOLOGICAL SENSITIVITY: STRATIFICATION VS. UNCLUSTERED POPULATION ANALYSIS
   • Slicing by predicted scores creates an illusion of extremes being easier (Δr = +0.51), which disappears under
     ground-truth slicing (Δr = +0.23, p = 0.167 NS).
   • Development analyses were consistent with substantial range restriction in middle performers (r_middle corr ≈ 0.68).
   • Performance tercile clustering (reproducing Caicedo-Acosta et al. 2021) yields r = 0.7838, R² = 0.5772, whereas
     unclustered population-level analysis produces r = 0.3824, R² = 0.1449.

4. THE BENCHMARK EVALUATION: ONE-SHOT SEALED COHORT EVALUATION (N=29)
   • Evaluated once under cryptographic lock (rerun_permitted: false): r = 0.2443, R² = +0.0318, MAE = 0.1353.
   • The locked 29-subject evaluation produced a positive point estimate, but the association was substantially
     attenuated relative to development and its confidence interval included zero; robust out-of-sample
     generalization was therefore not established.
===================================================================================================================
```

---

# Results

To maintain methodological hygiene and eliminate post-hoc selection bias, all empirical results are organized into three distinct epistemic tiers:
1. **Tier 1: Exploratory Cohort Analysis ($N=109$, all subjects, pre-cohort-split)** — Full-cohort modeling that evaluated signal presence, structural connectivity requirements, and target reliability, motivating the development protocol.
2. **Tier 2: Development Cohort Selection & Cross-Validation ($N=80$)** — Formal 5-fold cross-validated benchmark for target definition, feature set selection, model architecture comparison, range-restriction diagnostics, and exploratory hypothesis evaluation.
3. **Tier 3: Confirmatory Sealed-Test Evaluation ($N=29$, single one-shot test)** — An un-tampered, pre-locked evaluation on vaulted subjects providing the final assessment of cohort-level out-of-sample generalization.

---

## 1. Tier 1: Exploratory Analysis ($N = 109$, Pre-Cohort-Split)

Initial investigations evaluated whether resting-state EEG signals (eyes-open R01 and eyes-closed R02 baselines) correlate with continuous motor-imagery (MI) BCI performance across the full 109-subject PhysioNet EEGMMIDB cohort under leave-one-subject-out (LOSO) cross-validation.

### 1.1 Predictive Signal Presence and Baseline Comparisons
Across all 109 subjects, exploratory out-of-fold predictions indicated that resting-state neurophysiology carries a statistically detectable relationship with continuous motor-imagery decoding aptitude (Table 1).

**Table 1: Full-Cohort ($N=109$) LOSO Baseline and Graph Model Comparison (Exploratory)**  
*(Source: `outputs/research/final_predictive_validity/baseline_model_comparison.csv` and `bootstrap_comparison.csv`)*

| Model Architecture | Input Representation | Pearson $r$ | Parametric $p$-value | $R^2$ | MAE | RMSE | 95% Bootstrap CI ($r$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Mean Predictor (Zero-Rule)** | None (Cohort Mean) | -1.0000 | — | -0.0186 | 0.1196 | 0.1476 | — |
| **Ridge Regression** | 640-D Relative PSD | 0.3500 | $1.91 \times 10^{-4}$ | -0.0027 | 0.1152 | 0.1465 | — |
| **Support Vector Regression (RBF)** | 640-D Relative PSD | 0.3409 | $2.87 \times 10^{-4}$ | +0.0749 | 0.1156 | 0.1407 | — |
| **Random Forest** | 640-D Relative PSD | 0.4328 | $2.61 \times 10^{-6}$ | +0.1857 | 0.1076 | 0.1320 | $[0.2826, 0.5696]$ |
| **Primary GCN** | 64-ch PSD + Alpha wPLI Graph | **0.4615** | $\mathbf{4.40 \times 10^{-7}}$ | **+0.2119** | **0.1044** | **0.1298** | $[0.2976, 0.6044]$ |

The Primary Graph Convolutional Network (GCN, 3 layers, 64 hidden units, top 15% weighted phase-lag index [wPLI] edges) produced the highest exploratory point estimate ($r = 0.4615, R^2 = 0.2119, \text{MAE} = 0.1044$). However, in a paired bootstrap comparison (10,000 resamples), the margin over tabular Random Forest was modest ($\Delta \text{MAE} = -0.0031$, $95\%\text{ CI: } [-0.0113, +0.0050]$; $\Delta R^2 = +0.0275$, $95\%\text{ CI: } [-0.0928, +0.1496]$). Because the 95% confidence interval spans zero, the GCN did not show a statistically decisive advantage over tree ensembles on spectral features in this exploratory setting.

### 1.2 Negative Controls and Structural Ablations
To evaluate whether predictive performance reflected genuine neurophysiological association rather than pipeline artifacts or data leakage, three negative controls were evaluated:
1. **Subject-Identity Permutation Control:** Decoupling resting-state recordings from their corresponding subject target values while holding all preprocessing and model pipelines identical collapsed performance to chance ($r = 0.0228, \rho = 0.0943, R^2 = -25.40, \text{MAE} = 0.5509$; `subject_identity_negative_control.csv`), confirming that prediction requires veridical subject-specific features.
2. **Permutation Null Significance:** A 1,000-iteration target permutation test for Ridge regression yielded an empirical null distribution of $r_{\text{null}} = 0.0016 \pm 0.0935$, confirming the observed correlation ($r = 0.3500$) is strictly above chance ($p_{\text{perm}} < 0.001$; `permutation_null_results.csv`).
3. **Graph Topology Ablation:** To evaluate whether spatial graph topology contributes predictive information, the underlying connectivity matrix was systematically modified (`topology_ablation.csv`):
   - **Sparse Top-15% wPLI:** $r = 0.4615, R^2 = +0.2119, \text{MAE} = 0.1044$
   - **Fully Connected Dense Graph (all 2,016 pairs):** $r = -0.0005, R^2 = -48.43, \text{MAE} = 0.6443$
   - **Self-Loops Only (Disconnected nodes):** $r = 0.0323, R^2 = -34.88, \text{MAE} = 0.6869$
   - **Randomly Rewired Topology (Shuffled edge pairs):** $r = -0.0571, R^2 = -29.55, \text{MAE} = 0.5847$
   These ablations confirm that for graph architectures, spatial sparsity and biologically valid sensorimotor edge placement are necessary for stable performance under this implementation.

### 1.3 Target Reliability and Phenotypic Stability
Evaluating the motor-imagery target across separate sessions confirmed that the continuous decoding metric reflects a stable personal trait:
- Task 2 (Left vs. Right Hand) test-retest reliability: $\text{ICC}(3,1) = 0.6358$; split-half Spearman-Brown $r_{SB} = 0.7908$.
- Task 4 (Both Fists vs. Both Feet) test-retest reliability: $\text{ICC}(3,1) = 0.6821$; split-half Spearman-Brown $r_{SB} = 0.8586$.
- Cross-task correlation: Pearson $r = 0.5356$ ($p < 10^{-8}$).
- A single 6-run pooled classifier suffered from cross-task label conflict, dropping reliability to $\text{ICC} = 0.3423$. In contrast, the composite target ($0.5 \times [\text{Task 2} + \text{Task 4}]$) achieved split-half reliability of $r_{SB} \approx 0.8920$, preserving between-subject variance against trial-level estimation noise.

---

## 2. Tier 2: Development Cohort Selection & Cross-Validation ($N = 80$)

Following the exploratory phase, the dataset was partitioned via stratified sampling (seed 42, 4 strata based on composite target quartiles) into an 80-subject Development Cohort (`configs/development_cohort_v1.yaml`) and a 29-subject Sealed-Test Cohort (`configs/sealed_test_cohort_v1.yaml`). All subsequent feature design, architecture evaluation, and model freezing occurred strictly within the 80 development subjects using fixed 5-fold cross-validation (`configs/development_cv_folds_v1.yaml`).

### 2.1 Target Definition and Task Aptitude Structure
Cross-task construct analysis on the 80 development subjects (`dev_cross_task_construct_validity.csv`) revealed:
- Observed correlation between Task 2 and Task 4: Pearson $r = 0.5173$ [$95\%\text{ CI: } 0.3222, 0.6783$], $p = 7.12 \times 10^{-7}$; Spearman $\rho = 0.4764$.
- Spearman-Brown split-half reliabilities were $r_{xx} = 0.7908$ for Task 2 and $r_{yy} = 0.8586$ for Task 4.
- The disattenuated correlation was:
  $$r_{\text{disattenuated}} = \frac{r_{\text{observed}}}{\sqrt{r_{xx} \cdot r_{yy}}} = \frac{0.5173}{\sqrt{0.7908 \cdot 0.8586}} = \mathbf{0.6277} \quad [95\%\text{ CI: } 0.3910, 0.8232]$$
- Construct decomposition indicates that while $r^2_{\text{disattenuated}} = 39.4\%$ represents shared variance across motor-imagery tasks, $60.6\%$ of stable variance is task-specific. The composite provides a reproducible common-performance target while retaining task-specific variation.

### 2.2 Feature Set Selection
Five candidate feature spaces were compared under 5-fold CV on the development cohort (`reports/feature_comparison_development.csv`):

**Table 2: Feature Space Benchmark on Development Cohort ($N=80$, 5-Fold CV, Random Forest)**

| Feature Set | Dimension | Mean Fold $r \pm \text{SD}$ | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Selection Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Set A (Relative PSD Baseline)** | 640 | $0.4314 \pm 0.1089$ | 0.4178 | 0.1707 | 0.1040 | Baseline |
| **Set A (Full Spectral)** | 1,408 | $0.4267 \pm 0.1179$ | 0.4118 | 0.1672 | 0.1062 | Eliminated (Overfitting) |
| **Set B (PSD + Spectral Entropy)** | 768 | $0.4255 \pm 0.1513$ | 0.3948 | 0.1446 | 0.1057 | Eliminated (Noise injection) |
| **Set C (PSD + Individual Alpha Frequency [IAF])** | **643** | $\mathbf{0.4803 \pm 0.0906}$ | **0.4394** | **0.1895** | **0.1018** | **Selected / Pre-Locked** |
| **Set D (PSD + Entropy + IAF)** | 779 | $0.4240 \pm 0.1163$ | 0.3886 | 0.1398 | 0.1045 | Eliminated |

Feature Set C (640 relative power features across 5 bands and 64 channels + 3 global IAF summary metrics: mean EO IAF, mean EC IAF, and $\Delta\text{IAF}$) achieved the highest pooled OOF correlation ($r = 0.4394, p = 0.0000455$) and lowest MAE ($0.1018$, with $\text{RMSE} = 0.1279$), and was selected for the locked final configuration (`configs/final_configuration_v1.yaml`).

### 2.3 Model Architecture Comparison: Tabular vs. Graph Neural Networks
Under the 80-subject 5-fold CV protocol, deep graph architectures were compared directly against tabular baselines (`reports/architecture_comparison_development.csv`):

**Table 3: Architecture Benchmark on Development Cohort ($N=80$, 5-Fold CV)**  
*(Source: `reports/architecture_comparison_development.csv`)*

| Architecture | Parameter Count | Mean Fold $r \pm \text{SD}$ | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Generalization Outcome |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Random Forest (Set C)** | Ensemble (100 trees) | $\mathbf{0.4803 \pm 0.0906}$ | **0.4394** | **+0.1895** | **0.1018** | **Selected Final Model** |
| **GCN (3-Layer, wPLI Alpha)** | 11,521 | $0.2024 \pm 0.1881$ | 0.2253 | -0.3779 | 0.1321 | Underperformed Baselines |
| **GAT (3-Layer, 4-Head)** | 46,625 | $0.1785 \pm 0.3176$ | 0.2098 | -0.1369 | 0.1190 | Optimization Instability |
| **RGCN (3-Layer, Multi-Band)** | 59,521 | $0.1682 \pm 0.1834$ | 0.1475 | -0.4397 | 0.1403 | High Variance |

*(Note: Ridge regression on Set C was also evaluated on the development cohort as an exploratory linear reference for variance partitioning, achieving pooled OOF $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$ [`reports/phase2_hierarchical_models_benchmark.csv:7`]; it is analyzed strictly in Section 2.5 and was not promoted to the locked confirmatory pipeline).*

**Architectural Evaluation:** Graph-based architectures were not competitive with the selected classical baselines under the present sample-size and training regime. Several factors may contribute to this result, including limited sample size and the training protocol; however, the present experiments do not isolate the causal source of graph-model underperformance. Consequently, Random Forest (Set C) was locked as the sole primary predictive model (`configs/final_configuration_v1.yaml`).

### 2.4 Extremes vs. Middle Aptitude Analysis and Range Restriction
We examined whether prediction accuracy differs between extreme and middle performers (`dev_nested_cv_framings_comparison.csv`):
- **Methodological Evaluation:** Grouping subjects based on the model’s own predicted scores ($\hat{y}$) suggested an apparent difference between extreme and middle performers ($\Delta r = +0.5136$). However, grouping by $\hat{y}$ reflects model output confidence rather than ground-truth aptitude.
- **Ground-Truth Subgroup Analysis:** Partitioning subjects by true aptitude quartiles ($y \in Q_1 \cup Q_4$ vs. $y \in Q_2 \cup Q_3$, each $N=40$) revealed:
  - **Extremes ($Q_1 \cup Q_4$, $N=40$):** $r = 0.5526$ [$95\%\text{ CI: } 0.3382, 0.7207$], $p = 0.0002$ ($R^2 = 0.2579, \text{MAE} = 0.1471$).
  - **Middle ($Q_2 \cup Q_3$, $N=40$):** $r = 0.3256$ [$95\%\text{ CI: } 0.0522, 0.5786$], $p = 0.0374$ ($R^2 = -0.8819, \text{MAE} = 0.0565$).
  - **Between-Group Difference:** $\Delta r = +0.2270$ (Fisher $z = 1.2225, p = 0.2215$; Permutation test for $\Delta r$: $p = 0.1673$, **not statistically significant**).
- **Range Restriction Interpretation:** The development analyses were consistent with substantial range restriction, particularly in the middle-aptitude subgroup (standard deviation ratio $\text{SD}_{\text{cohort}} / \text{SD}_{\text{middle}} = 2.68$; Thorndike Case 2 corrected correlation $r \approx 0.6787$). However, the available analyses do not establish that range restriction fully explains the attenuation observed in the sealed cohort; sampling variation and population differences remain unresolved.
- **Residual Homoscedasticity:** Formal tests on OOF residuals indicated constant error variance across all quartiles (Breusch-Pagan $LM = 1.5795, p = 0.2088$; Levene $W = 1.2929, p = 0.2830$; Bartlett $B = 4.5097, p = 0.2114$; Fligner-Killeen $\chi^2 = 3.6297, p = 0.3043$; `oof_residuals_vs_truth.png`).

### 2.5 Commonality Analysis: Spectral Power vs. Functional Connectivity
To evaluate whether resting-state functional connectivity carries unique variance beyond spectral power, commonality analysis was conducted on the development cohort (`reports/phase2_commonality_variance_partition.csv`). Ridge regression serves as the primary linear projection baseline, with Random Forest reported as a secondary non-linear reference (Table 4).

**Table 4: Commonality Variance Partitioning (Spectral vs. Functional Connectivity, $N=80$)**

| Variance Component | Ridge Regression (Primary) | Random Forest (Secondary) |
| :--- | :---: | :---: |
| **Combined Model Explaining Total Variance ($R^2$)** | $R^2 = 0.2384$ ($r = 0.4886$) | $R^2 = 0.2113$ ($r = 0.4611$) |
| **Unique Spectral Variance ($U_{\text{Spectral}}$)** | $0.1258$ ($52.8\%$ of explained variance) | $0.1476$ ($69.9\%$ of explained variance) |
| **Unique Connectivity Variance ($U_{\text{Conn}}$)** | $0.0372$ ($15.6\%$ of explained variance) | $0.0217$ ($10.3\%$ of explained variance) |
| **Shared / Collinear Variance ($C$)** | $0.0754$ ($31.6\%$ of explained variance) | $0.0420$ ($19.9\%$ of explained variance) |
| **Permutation Test on Incremental $R^2$ ($\Delta R^2$)** | **One-sided $p = 0.0210$** (Two-sided $p = 0.0420$) | **One-sided $p = 0.0130$** (Two-sided $p = 0.0260$) |
| **Paired Wilcoxon Signed-Rank Test on MAE** | $W = 1348.0, p = 0.0960$ (NS) | $W = 1536.0, p = 0.3435$ (NS) |

**Metric Comparison:**
1. The incremental variance explained by functional connectivity ($\Delta R^2 = +0.0372$ for Ridge, $+0.0217$ for RF) is statistically significant under an intact-row permutation test ($p < 0.05$).
2. However, this effect did not produce a statistically detectable reduction in subject-level absolute prediction error (paired Wilcoxon test: Ridge $p = 0.0960$; RF $p = 0.3435$). In Random Forest, adding connectivity improved predictions in 42 subjects (52.5%) and worsened them in 38 (47.5%), with a median absolute error change of $-0.0032$. In Ridge, 44 subjects improved (55.0%) and 36 worsened (45.0%), with a median error change of $-0.0034$.
Thus, resting-state functional connectivity provides modest incremental signal in explained variance, though its utility is constrained by collinearity with spectral features.

### 2.6 Dynamic Functional Connectivity Analysis
Dynamic functional connectivity (sliding-window dFC) was evaluated to test whether time-varying connectivity states provide incremental predictive power (`outputs/research/dynamic_connectivity/`):
- Dynamic-only model: $r \approx 0.3080, R^2 \approx 0.0854$.
- Static connectivity baseline: $r \approx 0.4759, R^2 \approx 0.2258$.
- Combined static + dynamic model: $r \approx 0.4780, R^2 \approx 0.2284$.
- Incremental gain: $\Delta R^2 \approx 0.0026$.
No detectable incremental value was observed under the present two-minute resting-state protocol. The ultra-short 2-minute recording duration and short window lengths constrain the estimation of time-varying connectivity states, and these results should not be construed as a general refutation of dynamic connectivity under longer recording protocols.

### 2.7 Directed Connectivity Analysis (Prompt 5B Condition C)
To determine whether directed/effective connectivity contains information that undirected metrics do not, Phase Slope Index (PSI) was evaluated under corrected implementation constraints (exact 320-sample non-overlapping epochs, jackknife standard-deviation normalization, non-redundant DIRECTED-8 features; `outputs/research/effective_connectivity/audit/prompt5b/`):
- **Task 2 (Hand MI):**
  - Undirected baseline: $r = 0.3619, R^2 = 0.1269, \text{MAE} = 0.1147$.
  - Corrected combined directed model: $r = 0.4547, R^2 = 0.2018, \text{MAE} = 0.1096$.
  - Incremental gain: $\Delta R^2 = +0.0750$.
  - Significance testing: MSE sign-flip permutation $p = 0.0872$ (**the effect did not reach conventional statistical significance**); MAE Wilcoxon $p = 0.1761$; MAE sign-flip $p = 0.1370$.
- **Task 4 (Foot MI):**
  - Undirected baseline: $r = 0.4234, R^2 = 0.1792, \text{MAE} = 0.1268$.
  - Corrected combined directed model: $r = 0.3444, R^2 = 0.1165, \text{MAE} = 0.1322$.
  - Incremental change: $\Delta R^2 = -0.0627$ (degraded).
- **Task 2 vs. Task 4 Interaction:**
  - Normalized MSE reduction difference: $+0.1377$ [$95\%\text{ CI: } 0.0189, 0.2565$].
  - Paired $t$-test: $t(79) = 2.2712, p = 0.0259$.
  - Wilcoxon signed-rank test: $p = 0.0113$.
  - Sign-flip permutation test: $p = 0.0108$.
This demonstrates an exploratory task-dependent predictive pattern: resting-state directed connectivity features provided a positive predictive contribution for hand motor imagery (Task 2) but degraded prediction for foot motor imagery (Task 4).

### 2.8 Exploration of Alternative Modeling Hypotheses (Phase 3)
Two exploratory hypotheses were evaluated under 5-fold CV on the 80 development subjects (`reports/phase3_exploratory_hypotheses_benchmark.csv`):
- **Hypothesis A (Two-Stage Tiered Classification-then-Regression):** Hard-routing subjects by median aptitude reduced Random Forest out-of-sample $R^2$ from $+0.1866$ to $-0.0386$ ($\Delta R^2 = -0.2252, p = 0.0678$), with an increase in MAE ($0.1020 \to 0.1184, \Delta \text{MAE} = +0.0164$, Wilcoxon $W = 1102.0, p = 0.0352$). Soft mixture-of-experts also failed to improve performance ($R^2 = 0.1514, \Delta R^2 = -0.0352$).
- **Hypothesis B (Multi-Output Task 2 and Task 4 Modeling):** Fitting separate models to predict Task 2 ($r = 0.3681$) and Task 4 ($r = 0.3023$) and averaging their predictions yielded composite accuracy predictions virtually identical to direct composite modeling ($\Delta r = -0.0290, 95\%\text{ CI: } [-0.1011, +0.0339]$; $\Delta R^2 = -0.0243, 95\%\text{ CI: } [-0.0908, +0.0399]$; $\Delta \text{MAE} = +0.0012$, Wilcoxon $p = 0.6418$).
Both evaluations supported the locked single-stage direct composite pipeline.

---

## 3. Tier 3: Confirmatory Sealed-Test Evaluation ($N = 29$, Single One-Shot Test)

Following the completion of Tier 2, the pipeline configuration (Random Forest, Feature Set C, Composite Target) was locked (`configs/final_configuration_v1.yaml`). The model was trained once on all 80 development subjects and evaluated once on the 29 sealed-test subjects (`reports/sealed_test_final_evaluation.csv`, committed at `f1e04a0` with `rerun_permitted: false`).

### 3.1 Confirmatory Generalization Metrics
The final, uncalibrated out-of-sample performance on the sealed test cohort is presented in Table 5.

**Table 5: Final Confirmatory Sealed-Test Evaluation ($N=29$, Single One-Shot Run)**  
*(Source: `reports/sealed_test_final_evaluation_summary.yaml` and `reports/sealed_test_final_evaluation.csv`)*

| Metric | Point Estimate | 95% Bootstrap Confidence Interval | Significance Test | Epistemic Status |
| :--- | :---: | :---: | :---: | :--- |
| **Pearson Correlation ($r$)** | **0.244293** | $[-0.15139, +0.55546]$ | Permutation $p_{\text{one-sided}} = 0.09489$ ($p_{\text{two-sided}} = 0.19548$; Parametric $p = 0.20155$) | Confirmatory Benchmark |
| **Coefficient of Determination ($R^2$)** | **+0.031828** | $[-0.42449, +0.26220]$ | Bootstrap positive lower quartile | Confirmatory Benchmark |
| **Mean Absolute Error (MAE)** | **0.135289** | $[0.10803, 0.16315]$ | Reference: Zero-Rule baseline ($0.1476$) | Confirmatory Benchmark |
| **Root Mean Squared Error (RMSE)** | **0.154786** | $[0.12451, 0.18286]$ | Reference: Zero-Rule baseline ($0.1476$) | Confirmatory Benchmark |
| **Spearman Rank Correlation ($\rho$)** | **0.214066** | $[-0.21135, +0.56321]$ | Parametric $p = 0.264825$ | Confirmatory Benchmark |

*(Note: Per `configs/final_configuration_v1.yaml`, Random Forest on Feature Set C was the single locked model evaluated on the 29 sealed subjects under `rerun_permitted: false`).*

**Confirmatory Verdict:** The locked 29-subject evaluation produced a positive point estimate ($r = 0.244293, R^2 = 0.031828, \text{MAE} = 0.135289$), but the association was substantially attenuated relative to development and its confidence interval included zero; robust out-of-sample generalization was therefore not established.

### 3.2 Evaluation of Development-to-Sealed Attenuation
The attenuation from development ($r = 0.4394, R^2 = 0.1895$) to the sealed cohort ($r = 0.2443, R^2 = 0.0318$) is consistent with reduced ranking stability under the unseen-subject evaluation, but the present sample size does not permit the source of this discrepancy to be isolated. Contributing factors may include:
1. **Sampling Variation in Small Finite Cohorts ($N=29$):** With $N=29$, parameter estimation uncertainty is substantial. The empirical 95% bootstrap confidence interval for Pearson $r$ ($[-0.15139, +0.55546]$) encompasses the development point estimate ($0.4394$).
2. **Subgroup Ranking Attenuation:** Development analyses demonstrated that prediction was lower in middle-performing subjects ($r = 0.3256$) than at the extremes ($r = 0.5526$). Ranking stability in middle performers may have contributed to lower cohort-level correlation in the held-out sample.

### 3.3 Contextual Comparison: Caicedo-Acosta et al. (2021)
Previous literature, notably Caicedo-Acosta et al. (Sensors 2021), reported performance of $R^2 \approx 0.45\text{--}0.74$ on this dataset. Our reproduction (`reports/caicedo_reproduction_comparison.csv:3`) evaluated the effect of methodological choices:
1. **Methodological Sensitivity to Subject Stratification:** The magnitude of the observed association was highly sensitive to performance-based subject stratification. In a direct reproduction, Caicedo-style within-tier efficiency clustering yielded $r = 0.7838, R^2 = 0.5772, \text{MAE} = 0.0758$. The corresponding unclustered population-level analysis produced a substantially smaller association ($r = 0.3824, R^2 = 0.1449, \text{MAE} = 0.1150$). While within-tier analysis captures local subgroup structure, it evaluates a different target than population-wide generalization.
2. **Independent Sealed Evaluation:** When evaluated under population-level unclustered prediction with a sealed hold-out cohort, our observed values ($r = 0.2443, R^2 = 0.0318$) reflect unselected population out-of-sample predictability.

---

## 4. Synthesis and Overall Scientific Verdict

Does resting-state EEG meaningfully predict individual motor-imagery BCI performance?

Across the three tiers of evidence, the findings indicate: **Resting-state EEG features exhibit modest associations with subsequent BCI performance, suitable for exploratory screening rather than precise individualized calibration.**
- **Tier 1 ($N=109$ full cohort):** Confirmed an exploratory association ($r = 0.4615, p < 10^{-6}$), verified that spatial graph topology and electrode placements are necessary for graph modeling, and demonstrated that cross-task composite targets exhibit good test-retest reliability ($r_{SB} \approx 0.8920$).
- **Tier 2 ($N=80$ development):** Established that Random Forest on spectral and individual alpha frequency features (Set C, 643D) explained $\sim 19\%$ of out-of-fold variance ($r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$). Functional connectivity provided statistically significant incremental variance in linear modeling ($\Delta R^2 = +0.0372, p = 0.0210$), but did not yield a statistically detectable reduction in subject-level absolute prediction error ($p = 0.0960$).
- **Tier 3 ($N=29$ confirmatory sealed test):** Under un-tampered one-shot evaluation, the point estimate was $r = 0.2443$ ($R^2 = +0.0318, \text{MAE} = 0.1353$), with a 95% confidence interval spanning zero ($[-0.1514, 0.5555]$).

**Practical Translation for BCI Calibration:**
With an MAE of $\approx 10\% - 13\%$, resting-state EEG cannot replace active calibration for fine-grained decoder training. However, it may provide an empirical tool for **performance triage** — identifying potential low-aptitude performers prior to lengthy calibration sessions.

---

# Known Limitations, Weaknesses, and Open Issues

All statements, statistics, and conclusions are grounded in committed repository artifacts (`outputs/research/`, `reports/`, and `configs/`).

---

## 1. Data-Level Limitations (Theoretical & Structural Ceilings)

### 1.1 Psychometric Reliability and Theoretical Attenuation Reference
In classical psychometric test theory, the observable correlation between predictor $X$ and target $Y$ is bounded by their individual measurement reliabilities (Spearman's attenuation theorem):
$$r_{\text{observable}}(X, Y) \le \sqrt{r_{xx} \cdot r_{yy}}$$

A reliability-based attenuation calculation provides a theoretical reference rather than an empirical upper bound:
1. **Target Reliability ($r_{yy}$):**
   - The composite motor-imagery decoding target ($0.5 \times [\text{Task 2} + \text{Task 4}]$, CSP+LDA) achieved a split-half Spearman-Brown reliability of $r_{yy} \approx 0.8920$ ($\text{ICC}(3,1) \approx 0.741$).
   - Finite-trial binomial measurement error averages $SE \approx 4.5\%$ to $6.4\%$ per subject (`outputs/research/final_predictive_validity/target_uncertainty.csv`).
2. **Predictor Reliability ($r_{xx}$):**
   - Resting-state EEG features computed from 2-minute recordings exhibit moderate split-half stability, typically $r_{xx} \approx 0.65\text{--}0.75$.
3. **Theoretical Attenuation Reference:**
   - Setting $r_{xx} \approx 0.70$ and $r_{yy} \approx 0.88$, the reference correlation is:
     $$r_{\text{ref}} \approx \sqrt{0.70 \times 0.88} \approx \mathbf{0.785}$$
   - The corresponding reference explained variance ($R^2_{\text{ref}}$) is:
     $$R^2_{\text{ref}} \approx (0.785)^2 \approx \mathbf{0.616} \quad (61.6\%)$$
4. **Current Performance Relative to Theoretical Reference:**
   - On development subjects, Random Forest achieved pooled out-of-fold $r = 0.4394$ ($R^2 = 0.1895$).
   - On the sealed test cohort, performance was $r = 0.2443$ ($R^2 = 0.0318$).

### 1.2 Resting-State Recording Duration
- **Dataset Duration:** In the PhysioNet EEGMMIDB, baseline recordings are limited to Run R01 (60s Eyes Open) and Run R02 (60s Eyes Closed), totaling 120 seconds (2.0 minutes).
- **Epoch Extraction:** At 160 Hz with 2.0-second non-overlapping windows, each run yields 30 epochs (60 epochs total per subject).
- **Implication:** The 2-minute limit increases sampling variability of functional connectivity metrics (e.g., wPLI, coherence) relative to standard 5-to-10 minute clinical protocols.

---

## 2. Model- and Performance-Level Weaknesses

### 2.1 Complete Development-Cohort Benchmark Inventory
Table 6 catalogs models, feature sets, and architectural variations evaluated on the 80 development subjects (`configs/development_cohort_v1.yaml`) under 5-fold cross-validation (`configs/development_cv_folds_v1.yaml`).

**Table 6: Complete Benchmark Inventory of Tested Candidate Pipelines ($N=80$ Dev Cohort)**

| Category | Model / Pipeline Description | Feature Representation | Pooled OOF $r$ | Pooled OOF $R^2$ | Pooled OOF MAE | Verdict & Epistemic Status | Source File |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Baseline** | **Random Forest (Set C)** | **643-D PSD + IAF** | **0.4394** | **+0.1895** | **0.1018** | **LOCKED FINAL MODEL** | `feature_comparison_development.csv:5` |
| Feature Set | Set A: Relative PSD Baseline | 640-D Relative PSD | 0.4178 | +0.1707 | 0.1040 | Baseline | `feature_comparison_development.csv:2` |
| Feature Set | Set A: Full Spectral | 1,408-D Abs + Rel PSD | 0.4118 | +0.1672 | 0.1062 | Eliminated (Overfitting) | `feature_comparison_development.csv:3` |
| Feature Set | Set B: PSD + Spectral Entropy | 768-D PSD + Entropy | 0.3948 | +0.1446 | 0.1057 | Eliminated (Noise injection) | `feature_comparison_development.csv:4` |
| Feature Set | Set C: Full IAF (All 11-D) | 651-D PSD + Full IAF | 0.4294 | +0.1818 | 0.1037 | Eliminated (Redundant channels) | `feature_comparison_development.csv:6` |
| Feature Set | Set D: PSD + Entropy + IAF | 779-D PSD + Ent + IAF | 0.3886 | +0.1398 | 0.1045 | Eliminated | `feature_comparison_development.csv:7` |
| Architecture | Ridge Regression (Set C) | 643-D PSD + IAF | 0.4489 | +0.2012 | 0.1007 | Dev Linear Reference Only | `phase2_hierarchical_models_benchmark.csv:7` |
| Architecture | GCN (3-Layer, wPLI Alpha) | 11,521 weights (Graph) | 0.2253 | -0.3779 | 0.1321 | Underperformed Baselines | `architecture_comparison_development.csv:2` |
| Architecture | GAT (3-Layer, 4-Head) | 46,625 weights (Graph) | 0.2098 | -0.1369 | 0.1190 | Underperformed Baselines | `architecture_comparison_development.csv:3` |
| Architecture | RGCN (3-Layer, Multi-Band) | 59,521 weights (Graph) | 0.1475 | -0.4397 | 0.1403 | Underperformed Baselines | `architecture_comparison_development.csv:4` |
| Two-Stage | A1: Hard-Routing Two-Stage RF | 643-D PSD + IAF | 0.3911 | -0.0386 | 0.1184 | Underperformed Baseline | `phase3_exploratory_hypotheses_benchmark.csv:4` |
| Two-Stage | A2: Soft Mixture-of-Experts RF | 643-D PSD + IAF | 0.3902 | +0.1514 | 0.1030 | Underperformed Baseline | `phase3_exploratory_hypotheses_benchmark.csv:5` |
| Two-Stage | A3: Hard-Routing Ridge | 643-D PSD + IAF | 0.4336 | +0.0367 | 0.1101 | Underperformed Baseline | `phase3_exploratory_hypotheses_benchmark.csv:6` |
| Two-Stage | A4: Global RF + Tier Calibration | 643-D PSD + IAF | 0.4387 | +0.1337 | 0.1091 | Underperformed Baseline | `phase3_exploratory_hypotheses_benchmark.csv:7` |
| Multi-Task | B1: Recombined RF (T2 + T4) | 643-D PSD + IAF | 0.4073 | +0.1623 | 0.1032 | Equivalent to Baseline | `phase3_exploratory_hypotheses_benchmark.csv:8` |
| Multi-Task | B2: Recombined Ridge (T2 + T4) | 643-D PSD + IAF | 0.4389 | +0.1909 | 0.1013 | Equivalent to Baseline | `phase3_exploratory_hypotheses_benchmark.csv:9` |
| Neural Net | Deterministic MLP (3-Layer) | 643-D PSD + IAF | 0.3767 | +0.0296 | 0.1142 | Underperformed RF | `mc_dropout_uncertainty_benchmark.csv:3` |
| Neural Net | Monte Carlo Dropout MLP | 643-D PSD + IAF | 0.3687 | +0.0148 | 0.1153 | Underperformed RF | `mc_dropout_uncertainty_benchmark.csv:4` |
| Multimodal | Combined Spectral + wPLI (Ridge)| 771-D (643D + 128D wPLI) | 0.4886 | +0.2384 | 0.0965 | Exploratory Commonality Model | `phase2_commonality_variance_partition.csv:3` |
| Multimodal | Combined Spectral + wPLI (RF) | 771-D (643D + 128D wPLI) | 0.4611 | +0.2113 | 0.1012 | Exploratory Commonality Model | `phase2_commonality_variance_partition.csv:2` |

### 2.2 The $R^2$ vs. MAE Metric Divergence
A notable aspect of the commonality analysis is the divergence between explained cohort variance ($\Delta R^2$) and subject-level absolute error ($\Delta\text{MAE}$):
- **Significance of $\Delta R^2$:** Adding 128-D wPLI node strength to spectral features yielded an incremental $R^2$ increase of $\Delta R^2 = +0.0372$ in Ridge ($p = 0.0210$) and $\Delta R^2 = +0.0217$ in Random Forest ($p = 0.0130$).
- **Absolute Error Reduction ($\Delta\text{MAE}$):** Despite the significant $\Delta R^2$, the paired Wilcoxon signed-rank test on absolute errors failed to reach significance (Ridge $p = 0.0960$; Random Forest $p = 0.3435$).
- **Metric Properties:** $R^2$ squares errors, placing weight on shrinking larger deviations, whereas MAE evaluates linear deviations. In Random Forest, adding connectivity improved predictions in 42 subjects (52.5%) but worsened them in 38 (47.5%), with a median absolute error reduction of $-0.0032$.

---

## 3. The Sealed-Test Generalization Assessment

### 3.1 Quantitative Results
When the locked Random Forest model (Set C) was evaluated on the 29 sealed-test subjects (`reports/sealed_test_final_evaluation.csv`), performance was:
- **Pearson $r$:** $0.244293$ ($p = 0.20155$ parametric; one-sided permutation $p = 0.09489$).
- **$R^2$:** $+0.031828$.
- **MAE:** $0.135289$.
- **RMSE:** $0.154786$.
- **Spearman $\rho$:** $0.214066$ ($p = 0.264825$).

### 3.2 Evaluation of Shrinkage
The attenuation from development to the sealed cohort is consistent with reduced ranking stability under the unseen-subject evaluation, but the present sample size does not permit the source of this discrepancy to be isolated. Contributing factors may include finite sampling variation ($95\%\text{ CI: } [-0.15139, 0.55546]$), measurement noise, and cohort differences.

---

## 4. Methodological & External Validity Limitations

### 4.1 Single-Dataset Constraint (PhysioNet EEGMMIDB)
- All findings are derived from the 109-subject PhysioNet EEGMMIDB dataset, recorded at a single site using a 64-channel BCI2000 system.
- Generalizability across different EEG hardware, montage configurations, or patient populations remains to be evaluated in prospective external studies.

### 4.2 Preprocessing and Artifact Handling
- The PhysioNet EEGMMIDB recorded scalp channels exclusively and omitted dedicated electrooculography (EOG) leads.
- Resting-state recordings were processed through an automated ICA pipeline; however, because the protocol lacked dedicated bipolar EOG/ECG channels and proxy channels were not designated, zero components were rejected across the cohort.
- Effective artifact mitigation was accomplished through 1–40 Hz zero-phase FIR bandpass filtering, 60 Hz notch filtering, and static amplitude thresholding ($\pm 100\,\mu\text{V}$).

---

## 5. Epistemic Categorization: Ruled Out vs. Unresolved vs. Structural

Table 7 categorizes project hypotheses based on whether they were empirically unsupported under our protocols, remain unresolved open questions, or represent structural dataset constraints.

**Table 7: Epistemic Categorization of Research Hypotheses and Challenges**

| Status Category | Item / Hypothesis | Specific Evidence & Outcome |
| :--- | :--- | :--- |
| **Empirically Unsupported (Under Present Protocol)** | **Deep Graph Architectures (GCN, GAT, RGCN)** | Graph-based models did not achieve competitive performance ($R^2 = -0.3779$ to $-0.4397$). Tabular Random Forest ($R^2 = +0.1895$) provided stronger generalization at $N=80$. |
| **Empirically Unsupported** | **Two-Stage Tiered Classification-then-Regression** | Hard-routing reduced $R^2$ to $-0.0386$ and significantly increased absolute error ($\Delta\text{MAE} = +0.0164, p = 0.0352$). |
| **Empirically Unsupported** | **Multi-Output Task 2 & Task 4 Separate Modeling** | Recombining separate task models yielded composite accuracy predictions virtually identical to direct composite regression ($\Delta R^2 = -0.0243, p = 0.4594$). |
| **Empirically Unsupported** | **Monte Carlo Dropout Neural Regressors** | Averaging 100 stochastic dropout passes did not improve point accuracy over deterministic MLP ($\Delta R^2 = -0.0148, p = 0.5701$) and underperformed Random Forest ($\Delta R^2 = -0.1748$). |
| **Empirically Unsupported** | **Dynamic Functional Connectivity Incremental Value** | No detectable incremental value was observed under the present two-minute resting-state protocol ($\Delta R^2 \approx 0.0026$). |
| **Structurally Constrained (Dataset Limits)** | **Longer Resting-State Baseline Recordings** | EEGMMIDB natively provides 60s EO and 60s EC per subject; no additional baseline data exists in the archive. |
| **Structurally Constrained** | **Higher Target Reliability Through More MI Runs** | EEGMMIDB provides 3 runs per imagery task; finite-trial binomial measurement error ($\approx 4.5\text{--}6.4\%$) reflects this trial count. |
| **Structurally Constrained** | **Dedicated EOG-Guided ICA Artifact Rejection** | EEGMMIDB recorded zero bipolar EOG channels, precluding automated ocular artifact subtraction. |
| **Genuinely Unresolved (Open for Future Research)** | **External Multi-Site Cohort Validation** | Evaluating the locked model on independent external datasets remains an open topic. |
| **Genuinely Unresolved** | **Fine-Grained Ranking in the Mid-Aptitude Band** | Differentiating individuals within the $50\%\text{--}70\%$ decoding accuracy band remains an unresolved challenge. |
| **Genuinely Unresolved** | **Sample Size and Protocol Limits in Graph Models** | The extent to which larger sample sizes or alternative training protocols might enable competitive graph neural network performance remains to be tested. |

---

## 6. Summary for Manuscript Discussion

When presenting this work for peer review:
1. **Report the Confirmatory Benchmark Accurately:** Present $r = 0.2443$ ($R^2 = 0.0318$) as the held-out sealed benchmark, framed through finite-sample uncertainty ($N=29$) and attenuated out-of-sample generalization.
2. **Contextualize Practical Utility:** Resting-state EEG does not replace active calibration (MAE $\approx 10\%\text{--}13\%$). Its practical value lies in **screening triage** to detect potential non-responders prior to active calibration sessions.
3. **Emphasize Methodological Hygiene:** The transparent reporting of negative results (graph neural network underperformance, absence of incremental dynamic connectivity, stratification sensitivity) provides an empirical contribution to the BCI calibration literature.
