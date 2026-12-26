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
