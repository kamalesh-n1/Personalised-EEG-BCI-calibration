# Paper Source of Truth and Content Plan (V1)
## Personalised EEG BCI Calibration via Resting-State Connectivity Prediction

**Document Status**: 🔒 LOCKED BLUEPRINT & CONTENT SPECIFICATION  
**Date**: September 18, 2026  
**Target Submission**: IEEE Journal (IEEE Transactions on Neural Systems and Rehabilitation Engineering / IEEE Access / IEEE Transactions on Biomedical Engineering)  
**Evidence Hierarchy**:  
1. Locked final configuration (`configs/final_configuration_v1.yaml`)  
2. Locked sealed-test evaluation (`reports/sealed_test_final_evaluation_summary.yaml`, Commit `f1e04a0`)  
3. Authoritative Prompt 5B Condition C directed-connectivity analysis (`outputs/research/effective_connectivity/audit/prompt5b/`)  
4. Frozen target-definition results (`dev_cross_task_construct_validity.csv`)  
5. Frozen development benchmarks (`reports/feature_comparison_development.csv`, `reports/phase2_hierarchical_models_benchmark.csv`)  
6. Corrected Master Publication Report V2 (`reports/Master_Publication_Results_and_Limitations_Report_CORRECTED_V2.md`)  
7. Forensic Corrections Log (`audit/forensic_report_corrections.md`)  

---

## 1. Title Options

The following five title options are scientifically conservative, objective, and defensible. They strictly avoid promotional terminology (such as "accurate", "robust", "validated", "generalizable", "deep learning", or "novel"):

1. **Option 1 (Descriptive & Methodological - Recommended)**:  
   *Predicting Individual Motor-Imagery BCI Performance from Resting-State EEG: Evaluation of Spectral and Connectivity Features Across Development and Sealed Cohorts*
2. **Option 2 (Question-Oriented)**:  
   *Can Resting-State Electroencephalography Predict Subject-Specific Motor-Imagery BCI Aptitude? An Empirical Evaluation of Spectral and Network Representations*
3. **Option 3 (Focus on Commonality & Representations)**:  
   *Resting-State Spectral Power and Functional Connectivity as Predictors of Motor-Imagery BCI Decoding Performance: A Multi-Tier Evaluation*
4. **Option 4 (Focus on Pre-Calibration Assessment)**:  
   *Pre-Calibration Assessment of Motor-Imagery BCI Decoding from Resting-State EEG: Development Benchmarks and Sealed-Cohort Generalization*
5. **Option 5 (Concise & Direct)**:  
   *Resting-State EEG Predictors of Continuous Motor-Imagery BCI Performance: An Empirical Evaluation on the PhysioNet Cohort*

---

## 2. Abstract Blueprint

- **Background**: Inter-subject variability in motor-imagery brain–computer interface (MI-BCI) decoding performance imposes a substantial calibration burden, motivating pre-task screening methods based on resting-state electroencephalography (EEG).
- **Objective**: To investigate whether pre-task resting-state spectral power and functional connectivity representations predict continuous subject-level motor-imagery decoding aptitude prior to task calibration.
- **Methods**: Using the 109-subject PhysioNet EEGMMIDB dataset, a leakage-safe 5-fold cross-validated CSP+LDA decoder generated a continuous balanced-accuracy performance target pooled across hand and foot motor-imagery tasks (composite target split-half reliability $r_{SB} = 0.892$). Features included 640-channel relative power spectral density, individual alpha frequency (IAF), and weighted phase lag index (wPLI) connectivity. Evaluation followed a strict three-tier protocol: exploratory cohort analyses ($N=109$), a 5-fold cross-validated development benchmark ($N=80$), and a one-shot evaluation on a cryptographically locked sealed cohort ($N=29$).
- **Development Results**: On the 80-subject development cohort, a shallow Random Forest on spectral and IAF features (Feature Set C, 643D) achieved pooled out-of-fold Pearson $r = 0.4394$, $R^2 = 0.1895$, $\text{MAE} = 0.1018$, and $\text{RMSE} = 0.1279$ ($p = 0.0000455$). In orthogonal variance partitioning (Ridge), functional connectivity contributed an incremental $R^2$ of $+0.0372$ ($p = 0.0210$), but did not detectably reduce subject-level absolute error ($p = 0.0960$). Graph neural networks (GCN, GAT, RGCN) underperformed tabular baselines ($R^2 < 0$).
- **Sealed-Test Result**: On the 29-subject sealed cohort evaluated once after pipeline lock, the locked Random Forest achieved Pearson $r = 0.244293$ ($p = 0.20155$, $95\%\text{ CI: } [-0.15139, 0.55546]$), $R^2 = +0.031828$, $\text{MAE} = 0.135289$, and $\text{RMSE} = 0.154786$.
- **Main Interpretation**: While resting-state neurophysiology carries a detectable predictive association with subsequent motor-imagery performance during model development, the association attenuated substantially on unseen subjects, and its confidence interval included zero. Consequently, robust out-of-sample generalization was not established.
- **Limitations & Practical Utility**: Resting-state EEG features do not provide sufficient precision to replace task-specific calibration ($\text{MAE} \approx 10\%\text{--}13\%$), but exploratory analyses suggest potential utility for coarse pre-screening triage to identify potential low-aptitude performers prior to active calibration.

---

## 3. Core Research Question & Central Scientific Narrative

### Core Question:
> *"Can pre-task resting-state EEG predict a person's subsequent motor-imagery BCI performance before task-specific calibration?"*

### Central Scientific Narrative (Not a Chronological Diary):
1. **The Practical Need**: MI-BCI calibration is fatiguing and time-consuming. An effective pre-task screening instrument could triage users and save calibration resources.
2. **Establishing a Defensible Continuous Target**: Converting continuous BCI decoding performance into arbitrary binary "good vs. poor" classes discards meaningful variance. We establish a reliable continuous performance target by pooling hand (Task 2) and foot (Task 4) decoding accuracies into a composite measure ($r_{SB} \approx 0.892$).
3. **Benchmarking Predictive Representations**: In an 80-subject development cohort, spectral power combined with individual alpha frequency (Set C, 643D) provides the strongest tabular baseline ($r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$).
4. **Evaluating the Value of Connectivity**: Functional connectivity (wPLI) shares substantial collinearity with spectral features ($31.6\%$) and provides modest incremental explained variance ($\Delta R^2 = +0.0372, p = 0.0210$ in linear projection), but does not reliably reduce subject-level absolute prediction error ($p = 0.0960$).
5. **Evaluating Complex Model Classes**: Deep graph neural networks (GCN, GAT, RGCN), sliding-window dynamic connectivity, and two-stage routing fail to surpass regularized tabular and linear baselines under this sample size and protocol.
6. **The Unvarnished Generalization Reality**: Evaluating the locked development model on an untouched 29-subject sealed cohort yields $r = 0.244293$ ($R^2 = 0.031828, p = 0.20155$), with a confidence interval spanning zero. We document this attenuation honestly, establishing a rigorous reference point for the field.
7. **Resolving Discrepancies with Prior Literature**: We demonstrate that prior literature claims of $R^2 > 0.50$ are highly sensitive to performance-based subject stratification (tercile clustering yields $r = 0.7838, R^2 = 0.5772$, whereas unclustered population analysis yields $r = 0.3824, R^2 = 0.1449$).

---

## 4. Mandatory Evidence Tiers

The manuscript strictly enforces three epistemic tiers:
- **Tier 1: Exploratory / Full-Cohort Analyses ($N = 109$)**: Pre-cohort-split feasibility experiments evaluating signal presence, spatial topology ablations, and negative controls. Must be explicitly labeled as exploratory.
- **Tier 2: Development Cohort Cross-Validation ($N = 80$)**: Fixed 5-fold cross-validation on 80 development subjects for feature space comparison, architecture benchmarking, commonality variance decomposition, and exploratory connectivity hypotheses. Results must be described as development cross-validation, never as external validation.
- **Tier 3: Locked Sealed-Test Evaluation ($N = 29$)**: Single, one-shot evaluation on 29 cryptographically vaulted subjects with zero rerun permissions. Labeled strictly as **"Locked Sealed-Test Evaluation"** (not "Confirmatory Validation", because the confidence interval included zero and statistical significance was not attained).

---

## 5. Complete Content Decision Matrix

| Experiment / Analysis | Tier | Main Scientific Purpose | Key Result | Classification | Why Classified | Proposed Paper Location |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **MI Target Split-Half Reliability** | Tier 2 | Establish measurement reliability of task decoding | Task 2 SB $r_{SB} = 0.7908$; Task 4 SB $r_{SB} = 0.8586$; Composite $r_{SB} = 0.8920$ | **MAIN** | Proves continuous target possesses high reliability suitable for regression | Section IV-B / Results V-A |
| **Cross-Task Construct Validity** | Tier 2 | Evaluate construct overlap between hand and foot MI | Observed $r = 0.5173$, disattenuated $r = 0.6277$ ($39.4\%$ shared, $60.6\%$ task-specific) | **MAIN** | Justifies composite target while preserving effector distinctions | Section IV-B / Results V-A |
| **Composite Target Definition** | Tier 2 | Define locked continuous outcome metric | $\text{Target} = 0.5 \times (\text{Task 2} + \text{Task 4})$ 5-fold CSP+LDA balanced accuracy | **MAIN** | Primary dependent variable across all models | Section IV-B |
| **Latent-Factor SEM Modeling** | Tier 2 | Test if 2-indicator latent variable improves upon composite | Latent score correlated $r > 0.99$ with arithmetic composite | **SUPPLEMENTARY** | Confirms arithmetic composite captures common factor without adding complexity | Supplementary S1 |
| **Relative PSD Baseline (Set A)** | Tier 2 | Establish foundational 64-channel spectral representation | 640D relative PSD: pooled OOF $r = 0.4178, R^2 = 0.1707, \text{MAE} = 0.1040$ | **MAIN** | Foundational baseline for resting-state spectral prediction | Section IV-C / Results V-B |
| **Individual Alpha Frequency (Set C)** | Tier 2 | Test whether IAF summary metrics enhance spectral prediction | 643D PSD+IAF: pooled OOF $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$ ($\Delta R^2 = +0.0188$) | **MAIN** | Forms the locked primary feature representation (Feature Set C) | Section IV-C / Results V-B |
| **Spectral Entropy (Set B)** | Tier 2 | Test whether nonlinear signal complexity improves prediction | 768D PSD+Entropy reduced performance ($r = 0.3948, R^2 = 0.1446$) | **SUPPLEMENTARY** | Negative feature ablation; demonstrates entropy added noise | Supplementary S2 / Table S2 |
| **Full Spectral Expansion (Set D)** | Tier 2 | Evaluate high-dimensional absolute + relative spectral features | 1,408D Full Spectral overfit ($r = 0.4118, R^2 = 0.1672, \text{MAE} = 0.1062$) | **SUPPLEMENTARY** | Negative feature ablation showing parameter bloat | Supplementary S2 / Table S2 |
| **Random Forest Regressor (Locked)** | Tier 2 | Primary locked non-linear model on Feature Set C | Pooled OOF $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018, \text{RMSE} = 0.1279, p = 0.0000455$ | **MAIN** | Central development benchmark used for sealed evaluation | Section IV-D / Results V-B |
| **Ridge Regression (Linear Reference)** | Tier 2 | Provide linear projection baseline for variance partitioning | Pooled OOF $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$ | **MAIN** | Necessary regularized linear reference for orthogonal commonality analysis | Section IV-D / Results V-B, V-C |
| **Connectivity Baseline (wPLI Node)** | Tier 2 | Evaluate predictive capacity of phase connectivity alone | 128D wPLI alone: RF $r = 0.2638, R^2 = 0.0637$; Ridge $r = 0.3390, R^2 = 0.1126$ | **MAIN** | Establishes that connectivity alone underperforms spectral power | Section Results V-C |
| **Commonality Variance Partitioning** | Tier 2 | Quantify unique vs shared variance between spectral and connectivity | Unique spectral $= 52.8\%$; Unique conn $= 15.6\%$ ($\Delta R^2 = +0.0372, p = 0.0210$); MAE $p = 0.0960$ | **MAIN** | Direct test of whether connectivity adds information beyond spectral features | Section Results V-C |
| **Sensorimotor Alpha Connectivity Phenotype** | Tier 2 | Topographic network correlation with MI aptitude | Intra-sensorimotor alpha wPLI $r = 0.5015$; homologous interhemispheric $r = 0.4476$; C3-C4 $r = 0.3195$ | **SECONDARY** | Exploratory regional phenotype characterization; framed associatively | Section VI-A |
| **Homologous Interhemispheric wPLI** | Tier 2 | Evaluate bilateral sensorimotor phase coupling | Left-right homologous pair wPLI correlated $r = 0.4476$ with composite target | **SECONDARY** | Supports regional sensorimotor network engagement | Section VI-A |
| **Global Network Topology Metrics** | Tier 2 | Test graph summary metrics (clustering, path length, modularity) | Global metrics did not survive FDR correction ($r < 0.20, p > 0.10$) | **SUPPLEMENTARY** | Negative topological result showing localized networks matter, not global metrics | Supplementary S3 |
| **Graph Convolutional Networks (GCN)** | Tier 2 | Evaluate geometric deep learning under 5-fold CV | 3-Layer GCN underperformed ($r = 0.2253, R^2 = -0.3779, \text{MAE} = 0.1321$) | **SECONDARY** | Key negative architectural result; GNNs uncompetitive under small-sample regime | Section Results V-D |
| **Graph Attention Networks (GAT)** | Tier 2 | Test attention-weighted edge learning | 3-Layer GAT underperformed ($r = 0.2098, R^2 = -0.1369, \text{MAE} = 0.1190$) | **SECONDARY** | Shows multi-head attention did not overcome small-sample optimization limits | Section Results V-D |
| **Relational Graph Networks (RGCN)** | Tier 2 | Evaluate multi-band relational graph representation | 3-Layer RGCN underperformed ($r = 0.1475, R^2 = -0.4397, \text{MAE} = 0.1403$) | **SECONDARY** | Shows multi-relational parameter expansion aggravated out-of-sample error | Section Results V-D |
| **Dynamic Functional Connectivity (dFC)** | Tier 2 | Evaluate whether sliding-window connectivity kinetics add value | Static $r = 0.4759$; Static+Dynamic $r = 0.4780$ ($\Delta R^2 = +0.0026$); no detectable gain | **SUPPLEMENTARY** | Negative result demonstrating that ultra-short 2-min baselines constrain dFC | Section VI-B / Supplementary S4 |
| **Directed Connectivity (Prompt 5B Condition C)**| Tier 2 | Evaluate Phase Slope Index under clean jackknife normalization | Task 2: $\Delta R^2 = +0.0750$ ($p = 0.0872$ NS); Task 4: $\Delta R^2 = -0.0627$; Interaction $p = 0.0108$ | **SECONDARY** | Exploratory task-dependent predictive pattern; non-significant MSE reduction on Task 2 | Section VI-C |
| **Subgroup Range Restriction Analysis** | Tier 2 | Evaluate prediction accuracy across true aptitude tiers | Extremes $r = 0.5526$ vs Middle $r = 0.3256$ ($p = 0.2215$ NS); Thorndike middle $r = 0.6787$ | **DISCUSSION / LIMITATIONS** | Explains lower correlation in middle band; does not fully explain sealed attenuation | Section VII-B / Supplementary S5 |
| **Residual Homoscedasticity Diagnostics** | Tier 2 | Test regression error assumptions across target quartiles | Breusch-Pagan $p = 0.2088$; Levene $p = 0.2830$; Bartlett $p = 0.2114$; homoscedasticity supported | **SUPPLEMENTARY** | Confirms model errors meet standard regression assumptions | Supplementary S6 |
| **Two-Stage Tiered Routing (Phase 3A)** | Tier 2 | Test whether classification-then-regression improves performance | Hard-routing collapsed $R^2$ to $-0.0386$; MAE worsened significantly ($p = 0.0352$) | **SUPPLEMENTARY** | Negative modeling result ruling out two-stage discrete routing | Supplementary S7 |
| **Multi-Output Task Decomposition (Phase 3B)**| Tier 2 | Test whether separate task models improve composite prediction | Recombined model virtually identical to direct model ($\Delta r = -0.0290, \Delta R^2 = -0.0243$) | **SUPPLEMENTARY** | Negative modeling result justifying direct composite modeling | Supplementary S7 |
| **Monte Carlo Dropout Regressors** | Tier 2 | Evaluate epistemic uncertainty estimation via stochastic dropout | MC dropout MLP underperformed Random Forest ($R^2 = 0.0148$ vs RF $0.1895$) | **SUPPLEMENTARY** | Negative deep learning ablation; did not improve point accuracy | Supplementary S8 |
| **Coarse Screening / Triage Analysis** | Tier 2 | Evaluate binary classification at $<50\%$ and $<60\%$ thresholds | Development $\text{AUC} = 0.748$ (RF) and $0.761$ (Ridge) for identifying low-aptitude performers | **SECONDARY** | Translational screening triage; framed strictly as development-only evidence | Section VII-D |
| **Caicedo-Acosta Reproduction & Audit** | Tier 2 | Reproduce prior literature methodology on same dataset | Within-tier $r = 0.7838, R^2 = 0.5772$ vs unclustered population $r = 0.3824, R^2 = 0.1449$ | **MAIN** | Methodological critique demonstrating high sensitivity to performance stratification | Section Results V-E / Discussion VII-C |
| **Theoretical Attenuation Reference Bound** | Tier 2 | Compute classical psychometric attenuation reference from reliabilities | $r_{\text{ref}} = \sqrt{0.70 \times 0.88} = 0.785; R^2_{\text{ref}} = 0.616$ | **DISCUSSION / LIMITATIONS** | Provides theoretical psychometric reference frame, not an empirical upper bound | Section VII-A |
| **Preprocessing & ICA Execution Audit** | Tier 1/2 | Examine actual artifact rejection behavior across cohort | ICA fitted but rejected 0 components due to missing EOG leads; filtering + thresholding active | **MAIN** | Transparent, honest disclosure of actual preprocessing implementation | Section IV-A |
| **Negative Controls: Identity Permutation** | Tier 1 | Test whether predictions collapse when subject labels are shuffled | Shuffling target identities collapsed $r$ to $0.0228$ and $R^2$ to $-25.40$ | **SUPPLEMENTARY** | Proves predictions rely on veridical subject-specific features, not leakage | Supplementary S9 |
| **Negative Controls: Graph Rewiring** | Tier 1 | Test whether graph learning requires specific sensorimotor topology | Shuffled/rewired graph edges collapsed GCN performance to chance ($r = -0.0571$) | **SUPPLEMENTARY** | Confirms graph edge placement was functional within graph architectures | Supplementary S9 |
| **Locked Sealed-Test Evaluation ($N=29$)** | Tier 3 | One-shot evaluation on completely untouched vaulted subjects | Pearson $r = 0.244293$ ($p = 0.20155$), $R^2 = 0.031828$, $\text{MAE} = 0.135289$, $95\%\text{ CI: } [-0.15139, 0.55546]$ | **MAIN** | Central honest generalization result; proves association attenuated and unconfirmed | Section Results V-F |
| **Early Full-Cohort GCN ($N=109$)** | Tier 1 | Early exploratory pilot before cohort split firewall | 109-subject LOSO GCN gave $r = 0.4615, R^2 = 0.2119$ | **EXCLUDE** | Superseded by frozen $N=80$ development benchmark; would create narrative confusion | Exclude from primary results |

---

## 6. Figure Decision Matrix

| Figure | Experiment / Content | Current Status | Scientific Purpose | Classification | Action | Required Changes |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Figure 1** | Complete Pipeline Schematic | Needs Generation | Illustrate 3-stage pipeline: MI decoding, resting feature extraction, locked development CV, and sealed holdout evaluation | **MAIN** | **Create** | Design high-resolution vector schematic showing data flow, cohort split firewall, and feature spaces |
| **Figure 2** | Cross-Task Construct Validity | Available (`task2_task4_scatter.png`) | Display correlation between Task 2 (hand) and Task 4 (foot) decoding accuracies ($r=0.5173$, disattenuated $r=0.6277$) | **MAIN** | **Keep / Polish** | Update formatting to IEEE two-column style; annotate disattenuated variance partitioning ($39.4\%$ shared, $60.6\%$ task-specific) |
| **Figure 3** | Commonality Variance Decomposition | Needs Assembly | Bar chart showing Total, Unique Spectral, Unique Connectivity, and Shared variance for Ridge and Random Forest | **MAIN** | **Create** | Render clean grouped bar chart with permutation $p$-values annotated for incremental $R^2$ ($\Delta R^2 = +0.0372, p=0.0210$) |
| **Figure 4** | Locked Sealed-Test Generalization | Needs Rendering | Scatter plot of true vs predicted composite accuracy for $N=29$ sealed subjects, showing regression line, CI corridor, and unity line | **MAIN** | **Create** | Plot $N=29$ sealed predictions ($r=0.2443, R^2=0.0318$), unity line, and $95\%$ CI corridor; avoid overselling |
| **Figure 5** | Stratification Sensitivity (Caicedo Comparison) | Available in reports | Two-panel scatter comparing Caicedo-style within-tier clustering ($r=0.7838$) vs unclustered population ($r=0.3824$) | **MAIN** | **Create / Assemble** | Clean two-panel visualization demonstrating the impact of performance-based stratification |
| **Figure 6** | Exploratory Directed Connectivity Interaction | Available in audit | Interaction plot showing normalized MSE reduction for Task 2 ($+0.0750$) vs Task 4 ($-0.0627$), paired $t$ $p=0.0259$ | **SECONDARY** | **Create / Assemble** | Render paired subject-level $\Delta\text{MSE}$ plot illustrating effector-dependent predictive pattern |
| **Figure S1** | Subgroup Aptitude & Residual Homoscedasticity | Available (`oof_residuals_vs_truth.png`) | Scatter of residuals vs true target with quartile boxplots demonstrating constant error variance across tiers | **SUPPLEMENTARY** | **Keep** | Format as Supplementary Figure S1; add Levene and Breusch-Pagan test annotations |
| **Figure S2** | MI Target Uncertainty & Trial Distributions | Available (`trial_accuracy_distribution.png`) | Histogram of subject decoding accuracies and binomial trial-level sampling error corridors | **SUPPLEMENTARY** | **Keep** | Format as Supplementary Figure S2 |
| **Figure S3** | Dynamic Connectivity Reliability vs Prediction | Needs Assembly | Split-half reliability across sliding-window metrics and static vs dynamic predictive comparison | **SUPPLEMENTARY** | **Create** | Assemble 2-panel figure showing dFC reliability decay and $\Delta R^2 = 0.0026$ |
| **Figure S4** | Structural Topology Ablations & Negative Controls | Available in tables | Bar chart showing performance collapse under identity shuffle and random edge rewiring | **SUPPLEMENTARY** | **Create** | Assemble negative control bar chart for Supplementary Material |
| **Figure Obsolete 1** | GCN Scatter Plot ($N=109$) | Obsolete (`outputs/.../gcn_scatter_plot.png`) | Scatter plot of early uncalibrated 109-subject GCN | **EXCLUDE** | **Exclude** | Superseded by locked Random Forest Set C evaluation |
| **Figure Obsolete 2** | Bland-Altman Plot ($N=109$) | Obsolete (`outputs/.../bland_altman_plot.png`) | Bland-Altman plot of early GCN model | **EXCLUDE** | **Exclude** | Superseded by locked Random Forest Set C evaluation |
| **Figure Obsolete 3** | Model 1 vs Model 2 Head-to-Head | Obsolete (`reports/model1_vs_model2_head_to_head.png`) | Head-to-head bar comparison of old pilot models | **EXCLUDE** | **Exclude** | Superseded by canonical hierarchical benchmark table |

---

## 7. Table Decision Matrix

| Table | Contents | Classification | Reason | Required Corrections |
| :--- | :--- | :---: | :--- | :--- |
| **Table 1** | Dataset & Cohort Demographics / Allocation | **MAIN** | Establishes experimental parameters and strict cohort firewall transparency | Report 64 channels, 160 Hz, 2 min duration, $N=80$ Dev vs $N=29$ Sealed split (seed 42) |
| **Table 2** | Feature Space Development Benchmark | **MAIN** | Documents empirical feature selection justifying locked Feature Set C (643D PSD+IAF) | Ensure locked values: Set C $r=0.4394, R^2=0.1895, \text{MAE}=0.1018$ (do NOT use $0.1084$) |
| **Table 3** | Model Architecture Benchmark | **MAIN** | Demonstrates tabular models outperforming deep graph models under small-sample regime | Ensure exact values: RF $R^2=+0.1895$, Ridge $R^2=+0.2012$, GCN $R^2=-0.3779$, GAT $R^2=-0.1369$, RGCN $R^2=-0.4397$ |
| **Table 4** | Commonality Variance Partitioning | **MAIN** | Answers core scientific question regarding incremental value of functional connectivity | Report Ridge unique conn $\Delta R^2=+0.0372$ ($p=0.0210$), RF $\Delta R^2=+0.0217$ ($p=0.0130$), MAE Wilcoxon $p=0.0960$ and $0.3435$ |
| **Table 5** | Locked Sealed-Test Final Evaluation | **MAIN** | Central generalization result of the manuscript | Report exact values: $r=0.244293, R^2=0.031828, \text{MAE}=0.135289, \text{RMSE}=0.154786$, bootstrap CIs; do NOT oversell |
| **Table 6** | Methodological Sensitivity Comparison | **MAIN** | Core methodological critique resolving literature discrepancies in apparent predictability | Report Caicedo within-tier $r=0.7838, R^2=0.5772$ vs unclustered $r=0.3824, R^2=0.1449$ vs sealed $r=0.2443$ |
| **Table 7** | Directed Connectivity Performance (Prompt 5B) | **SECONDARY** | Documents exploratory effector-specific directed connectivity finding in Section VI | Report Task 2 $\Delta R^2=+0.0750$ ($p=0.0872$ NS); Task 4 $\Delta R^2=-0.0627$; Interaction $t(79)=2.2712, p=0.0259$, sign-flip $p=0.0108$ |
| **Table S1** | Target Construct & Reliability Decomposition | **SUPPLEMENTARY** | Psychometric foundation establishing reliability and construct validity of decoding target | Include exact bootstrap 95% CIs for observed ($r=0.5173$) and disattenuated ($r=0.6277$) correlations |
| **Table S2** | Subgroup Range-Restriction Diagnostics | **SUPPLEMENTARY** | Provides empirical evidence for range restriction in middle-performing subgroup | Report Extremes $r=0.5526$, Middle $r=0.3256$, Thorndike corrected $r=0.6787$, Levene $p=0.2830$ |
| **Table S3** | Alternative Exploratory Modeling Hypotheses | **SUPPLEMENTARY** | Demonstrates thorough investigation of rejected modeling formulations | Report Phase 3 benchmark results confirming all alternative hypotheses underperformed locked baseline |
| **Table S4** | Dynamic Functional Connectivity Benchmark | **SUPPLEMENTARY** | Documents negative dynamic connectivity result under 2-minute baseline protocol | Report static $r=0.4759, R^2=0.2258$ vs combined $r=0.4780, R^2=0.2284$ ($\Delta R^2=+0.0026$) |
| **Table S5** | Preprocessing Pipeline & Channel Audit | **SUPPLEMENTARY** | Guarantees complete signal processing reproducibility and transparent ICA reporting | Explicitly disclose that ICA was fitted but removed 0 components due to absence of dedicated EOG leads |
| **Table S6** | Coarse Screening / Triage Performance | **SUPPLEMENTARY** | Provides empirical data supporting practical screening triage discussion | Report development AUCs (RF AUC$=0.748$, Ridge AUC$=0.761$); label strictly as exploratory development evidence |
| **Table Obsolete 1**| Master Statistical Table $N=109$ | **EXCLUDE** | Superseded by 3-tier reporting and frozen $N=80$ development benchmark | Exclude completely from paper |

---

## 8. Final Paper Numerical Source of Truth

Every number listed below is verified, authoritative, and safe to reproduce in the final manuscript.

### 1. Target Definition and Reliability ($N = 80$ Development Cohort)
- **Task 2 (Hand MI) Decoding Accuracy**: Mean $= 0.6010 \pm 0.1612$, Range $= [0.2857, 0.9524]$. Source: `reports/target_sensitivity.csv`.
- **Task 4 (Foot MI) Decoding Accuracy**: Mean $= 0.5872 \pm 0.1534$, Range $= [0.3095, 0.9286]$. Source: `reports/target_sensitivity.csv`.
- **Composite Target**: Arithmetic mean $0.5 \times (\text{Task 2} + \text{Task 4})$. Mean $= 0.5941 \pm 0.1298$, Range $= [0.3690, 0.8810]$. Source: `reports/target_sensitivity.csv`.
- **Task 2 Test-Retest Reliability**: Split-half Spearman-Brown $r_{SB} = 0.7908$; $\text{ICC}(3,1) = 0.6358$. Source: `outputs/research/target_reliability/`.
- **Task 4 Test-Retest Reliability**: Split-half Spearman-Brown $r_{SB} = 0.8586$; $\text{ICC}(3,1) = 0.6821$. Source: `outputs/research/target_reliability/`.
- **Composite Target Split-Half Reliability**: $r_{SB} = 0.8920$; $\text{ICC}(3,1) = 0.7410$. Source: `outputs/research/target_reliability/`.
- **Cross-Task Observed Correlation**: Pearson $r = 0.5173$ ($95\%\text{ CI: } [0.3222, 0.6783], p = 7.12 \times 10^{-7}$); Spearman $\rho = 0.4764$ ($p = 8.95 \times 10^{-6}$). Source: `reports/dev_cross_task_construct_validity.csv`.
- **Disattenuated Correlation**: $r_{\text{disatt}} = 0.6277$ ($95\%\text{ CI: } [0.3910, 0.8232]$). Source: `reports/dev_cross_task_construct_validity.csv`.
- **Construct Variance Partitioning**: Shared reliable variance $= 39.4\%$; Task-specific reliable variance $= 60.6\%$. Source: `reports/dev_cross_task_construct_validity.csv`.

### 2. Locked Development Benchmark ($N = 80$, 5-Fold Cross-Validation)
- **Model Architecture**: `RandomForestRegressor(n_estimators=100, max_depth=5, max_features='sqrt', random_state=42)`. Source: `configs/final_configuration_v1.yaml`.
- **Feature Set C**: 643 dimensions (640 relative PSD across 5 bands + 3 IAF summary metrics: mean EO IAF, mean EC IAF, $\Delta\text{IAF}$). Source: `configs/final_configuration_v1.yaml`.
- **Pooled Out-of-Fold Performance**:
  - Pearson $r = 0.4394$ ($p = 0.0000455$). Source: `reports/feature_comparison_development.csv:5`.
  - Coefficient of Determination $R^2 = 0.1895$. Source: `reports/feature_comparison_development.csv:5`.
  - Mean Absolute Error $\text{MAE} = 0.1018$ (any appearance of $0.1084$ is stale and WRONG). Source: `reports/feature_comparison_development.csv:5`.
  - Root Mean Squared Error $\text{RMSE} = 0.1279$. Source: `reports/feature_comparison_development.csv:5`.
- **Mean Fold Cross-Validation Metrics**:
  - Mean Fold Pearson $r = 0.4803 \pm 0.0906$. Source: `reports/feature_comparison_development.csv:5`.
  - Mean Fold $R^2 = 0.1769 \pm 0.0864$. Source: `reports/feature_comparison_development.csv:5`.
  - Mean Fold $\text{MAE} = 0.1018 \pm 0.0138$. Source: `reports/feature_comparison_development.csv:5`.
- **Ridge Regression Reference on Set C**:
  - Pooled Out-of-Fold Pearson $r = 0.4489$. Source: `reports/phase2_hierarchical_models_benchmark.csv:7`.
  - Coefficient of Determination $R^2 = 0.2012$. Source: `reports/phase2_hierarchical_models_benchmark.csv:7`.
  - Mean Absolute Error $\text{MAE} = 0.1007$ (any appearance of $0.1062$ is stale and WRONG). Source: `reports/phase2_hierarchical_models_benchmark.csv:7`.

### 3. Locked Sealed-Test Evaluation ($N = 29$, Single One-Shot Run)
- **Evaluation Protocol**: Model trained once on all 80 development subjects; evaluated once on 29 sealed subjects under `rerun_permitted: false`. Source: `reports/sealed_test_final_evaluation_summary.yaml` (Commit `f1e04a0`).
- **Point Estimates**:
  - Pearson $r = 0.244293$ ($p = 0.20155$, two-sided parametric). Source: `reports/sealed_test_final_evaluation_summary.yaml:12`.
  - Spearman Rank Correlation $\rho = 0.214066$ ($p = 0.264825$). Source: `reports/sealed_test_final_evaluation_summary.yaml:14`.
  - Coefficient of Determination $R^2 = +0.031828$. Source: `reports/sealed_test_final_evaluation_summary.yaml:16`.
  - Mean Absolute Error $\text{MAE} = 0.135289$. Source: `reports/sealed_test_final_evaluation_summary.yaml:18`.
  - Root Mean Squared Error $\text{RMSE} = 0.154786$. Source: `reports/sealed_test_final_evaluation_summary.yaml:20`.
- **10,000-Resample Non-Parametric Percentile Bootstrap 95% CIs**:
  - Pearson $r$: $[-0.15139, +0.55546]$. Source: `reports/sealed_test_final_evaluation_summary.yaml:24`.
  - Spearman $\rho$: $[-0.21135, +0.56321]$. Source: `reports/sealed_test_final_evaluation_summary.yaml:26`.
  - $R^2$: $[-0.42449, +0.26220]$. Source: `reports/sealed_test_final_evaluation_summary.yaml:28`.
  - MAE: $[0.10803, 0.16315]$. Source: `reports/sealed_test_final_evaluation_summary.yaml:30`.
  - RMSE: $[0.12451, 0.18286]$. Source: `reports/sealed_test_final_evaluation_summary.yaml:32`.
- **10,000-Iteration Permutation Significance Tests**:
  - Two-sided permutation $p = 0.19548$. Source: `reports/sealed_test_final_evaluation_summary.yaml:38`.
  - One-sided permutation $p = 0.09489$. Source: `reports/sealed_test_final_evaluation_summary.yaml:40`.

### 4. Feature Selection Benchmark ($N = 80$, 5-Fold CV)
- **Set A (640D Relative PSD)**: $r = 0.4178, R^2 = 0.1707, \text{MAE} = 0.1040$. Source: `reports/feature_comparison_development.csv:2`.
- **Set A (1,408D Full Spectral)**: $r = 0.4118, R^2 = 0.1672, \text{MAE} = 0.1062$. Source: `reports/feature_comparison_development.csv:3`.
- **Set B (768D PSD + Spectral Entropy)**: $r = 0.3948, R^2 = 0.1446, \text{MAE} = 0.1057$. Source: `reports/feature_comparison_development.csv:4`.
- **Set C (643D PSD + IAF Summary)**: $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$. Source: `reports/feature_comparison_development.csv:5`.
- **Set C (651D PSD + Full 11D IAF)**: $r = 0.4294, R^2 = 0.1818, \text{MAE} = 0.1037$. Source: `reports/feature_comparison_development.csv:6`.
- **Set D (779D PSD + Entropy + IAF)**: $r = 0.3886, R^2 = 0.1398, \text{MAE} = 0.1045$. Source: `reports/feature_comparison_development.csv:7`.

### 5. Connectivity & Commonality Analysis ($N = 80$ Development Cohort)
- **Ridge Regression (Primary Linear Commonality)**:
  - Spectral Alone (643D): $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$. Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Connectivity Alone (128D wPLI): $r = 0.3390, R^2 = 0.1126, \text{MAE} = 0.1065$. Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Combined (771D): $r = 0.4886, R^2 = 0.2384, \text{MAE} = 0.0965$. Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Unique Spectral Variance: $U_{\text{Spectral}} = 0.1258$ ($52.8\%$ of total explained variance). Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Unique Connectivity Variance: $U_{\text{Conn}} = 0.0372$ ($15.6\%$ of total explained variance). Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Shared / Collinear Variance: $C = 0.0754$ ($31.6\%$ of total explained variance). Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Permutation Test on $\Delta R^2 = +0.0372$: One-sided $p = 0.0210$ (Two-sided $p = 0.0420$). Source: `reports/phase2_commonality_variance_partition.csv:3`.
  - Paired Wilcoxon Test on Absolute Error ($\Delta\text{MAE} = -0.0042$): $W = 1348.0, p = 0.0960$ (NS). Source: `reports/phase2_commonality_variance_partition.csv:3`.
- **Random Forest (Secondary Non-Linear Commonality)**:
  - Spectral Alone: $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$. Source: `reports/phase2_commonality_variance_partition.csv:2`.
  - Connectivity Alone: $r = 0.2638, R^2 = 0.0637, \text{MAE} = 0.1118$. Source: `reports/phase2_commonality_variance_partition.csv:2`.
  - Combined: $r = 0.4611, R^2 = 0.2113, \text{MAE} = 0.1012$. Source: `reports/phase2_commonality_variance_partition.csv:2`.
  - Unique Spectral: $0.1476$ ($69.9\%$); Unique Connectivity: $0.0217$ ($10.3\%$); Shared: $0.0420$ ($19.9\%$). Source: `reports/phase2_commonality_variance_partition.csv:2`.
  - Permutation Test on $\Delta R^2 = +0.0217$: One-sided $p = 0.0130$ (Two-sided $p = 0.0260$). Source: `reports/phase2_commonality_variance_partition.csv:2`.
  - Paired Wilcoxon Test on Absolute Error: $W = 1536.0, p = 0.3435$ (NS). Source: `reports/phase2_commonality_variance_partition.csv:2`.

### 6. Directed Connectivity / Phase Slope Index (Prompt 5B Condition C)
- **Task 2 (Hand MI)**:
  - Undirected baseline: $r = 0.3619, R^2 = 0.1269, \text{MAE} = 0.1147$. Source: `outputs/research/effective_connectivity/audit/prompt5b/task2_corrected_metrics.csv`.
  - Corrected combined directed model: $r = 0.4547, R^2 = 0.2018, \text{MAE} = 0.1096$. Source: `outputs/research/effective_connectivity/audit/prompt5b/task2_corrected_metrics.csv`.
  - Incremental gain: $\Delta R^2 = +0.0750$. Source: `outputs/research/effective_connectivity/audit/prompt5b/task2_corrected_metrics.csv`.
  - MSE Sign-Flip Permutation Test: $p = 0.0872$ (did not reach conventional statistical significance). Source: `outputs/research/effective_connectivity/audit/prompt5b/`.
  - MAE Wilcoxon Test: $p = 0.1761$; MAE Sign-Flip: $p = 0.1370$. Source: `outputs/research/effective_connectivity/audit/prompt5b/`.
- **Task 4 (Foot MI)**:
  - Undirected baseline: $r = 0.4234, R^2 = 0.1792, \text{MAE} = 0.1268$. Source: `outputs/research/effective_connectivity/audit/prompt5b/task4_corrected_metrics.csv`.
  - Corrected combined directed model: $r = 0.3444, R^2 = 0.1165, \text{MAE} = 0.1322$. Source: `outputs/research/effective_connectivity/audit/prompt5b/task4_corrected_metrics.csv`.
  - Incremental change: $\Delta R^2 = -0.0627$ (degraded). Source: `outputs/research/effective_connectivity/audit/prompt5b/task4_corrected_metrics.csv`.
- **Task 2 vs. Task 4 Interaction**:
  - Normalized MSE reduction difference: $+0.1377$ ($95\%\text{ CI: } [0.0189, 0.2565]$). Source: `outputs/research/effective_connectivity/audit/prompt5b/interaction_test.csv`.
  - Paired $t$-test: $t(79) = 2.2712, p = 0.0259$. Source: `outputs/research/effective_connectivity/audit/prompt5b/interaction_test.csv`.
  - Wilcoxon signed-rank test: $p = 0.0113$. Source: `outputs/research/effective_connectivity/audit/prompt5b/interaction_test.csv`.
  - Sign-flip permutation test: $p = 0.0108$. Source: `outputs/research/effective_connectivity/audit/prompt5b/interaction_test.csv`.

### 7. Dynamic Functional Connectivity Analysis
- **Dynamic-only Model**: $r \approx 0.3080, R^2 \approx 0.0854$. Source: `outputs/research/dynamic_connectivity/`.
- **Static Connectivity Baseline**: $r \approx 0.4759, R^2 \approx 0.2258$. Source: `outputs/research/dynamic_connectivity/`.
- **Combined Static + Dynamic**: $r \approx 0.4780, R^2 \approx 0.2284$. Source: `outputs/research/dynamic_connectivity/`.
- **Incremental Gain**: $\Delta R^2 \approx 0.0026$ (no detectable incremental value under 2-minute protocol). Source: `outputs/research/dynamic_connectivity/`.

### 8. Graph Neural Networks Benchmark ($N = 80$, 5-Fold CV)
- **3-Layer GCN (wPLI Alpha)**: $r = 0.2253 \pm 0.1881, R^2 = -0.3779, \text{MAE} = 0.1321$. Source: `reports/architecture_comparison_development.csv:2`.
- **3-Layer GAT (4-Head)**: $r = 0.2098 \pm 0.3176, R^2 = -0.1369, \text{MAE} = 0.1190$. Source: `reports/architecture_comparison_development.csv:3`.
- **3-Layer RGCN (Multi-Band)**: $r = 0.1475 \pm 0.1834, R^2 = -0.4397, \text{MAE} = 0.1403$. Source: `reports/architecture_comparison_development.csv:4`.

### 9. Prior-Art Comparison / Caicedo-Acosta Reproduction
- **Caicedo-Style Within-Tier Reproduction**: $r = 0.7838, R^2 = 0.5772, \text{MAE} = 0.0758$. Source: `reports/caicedo_reproduction_comparison.csv:3`.
- **Unclustered Population Analysis**: $r = 0.3824, R^2 = 0.1449, \text{MAE} = 0.1150$. Source: `reports/caicedo_reproduction_comparison.csv:3`.
- **Locked Sealed-Test Benchmark**: $r = 0.2443, R^2 = 0.0318, \text{MAE} = 0.1353$. Source: `reports/caicedo_reproduction_comparison.csv:3`.

### 10. Range Restriction and Residual Diagnostics
- **True Extremes Subgroup ($Q_1 \cup Q_4, N=40$)**: $r = 0.5526$ ($95\%\text{ CI: } [0.3382, 0.7207], p = 0.0002$), $R^2 = 0.2579, \text{MAE} = 0.1471$. Source: `dev_nested_cv_framings_comparison.csv`.
- **Middle Performers Subgroup ($Q_2 \cup Q_3, N=40$)**: $r = 0.3256$ ($95\%\text{ CI: } [0.0522, 0.5786], p = 0.0374$), $R^2 = -0.8819, \text{MAE} = 0.0565$. Source: `dev_nested_cv_framings_comparison.csv`.
- **Between-Group Difference**: $\Delta r = +0.2270$ (Fisher $z = 1.2225, p = 0.2215$; Permutation $p = 0.1673$, NS). Source: `dev_nested_cv_framings_comparison.csv`.
- **Thorndike Case 2 Corrected Middle Correlation**: $r_{\text{corrected}} \approx 0.6787$ ($\text{SD}_{\text{cohort}} / \text{SD}_{\text{middle}} = 2.68$). Source: `dev_nested_cv_framings_comparison.csv`.
- **Residual Quartile Standard Deviations**: Q1 $\text{SD} = 0.0738$, Q2 $\text{SD} = 0.0542$, Q3 $\text{SD} = 0.0793$, Q4 $\text{SD} = 0.0888$. Source: `reports/development_oof_predictions.csv`.
- **Homoscedasticity Tests**: Breusch-Pagan $p = 0.2088$; Levene $W = 1.2929, p = 0.2830$; Bartlett $B = 4.5097, p = 0.2114$; Fligner-Killeen $\chi^2 = 3.6297, p = 0.3043$. Source: `dev_nested_cv_framings_comparison.csv`.

### 11. Coarse Screening / Triage Metrics ($N = 80$ Development Cohort)
- **$<60\%$ Decoding Accuracy Threshold**: Random Forest $\text{AUC} = 0.748$; Ridge $\text{AUC} = 0.761$. Source: `outputs/research/bci_screening/`.
- **$<50\%$ Decoding Accuracy Threshold (Non-Responders)**: Sensitivity $\approx 82\%$, Specificity $\approx 68\%$. Source: `outputs/research/bci_screening/`.

---

## 9. Claim Ladder

Every scientific claim in the paper must be calibrated against this explicit five-level hierarchy:

```
====================================================================================================
CLAIM LADDER FOR FINAL MANUSCRIPT
====================================================================================================

LEVEL 1 — DIRECTLY ESTABLISHED BY LOCKED REPOSITORY EVIDENCE
• The composite decoding target has high split-half reliability (r_SB = 0.8920).
• Task 2 and Task 4 decoding accuracies share 39.4% true variance (disattenuated r = 0.6277).
• Tabular Random Forest on 643D spectral+IAF features achieved r = 0.4394, R² = 0.1895, MAE = 0.1018
  under 5-fold CV on the 80 development subjects.
• In orthogonal linear decomposition, functional connectivity added unique explained variance
  (ΔR² = +0.0372, p = 0.0210), but did not detectably reduce absolute error (MAE Wilcoxon p = 0.0960).
• On the 29 sealed subjects evaluated once after model lock, performance was r = 0.244293 (p = 0.20155)
  and R² = 0.031828, with a 95% bootstrap confidence interval spanning zero ([-0.15139, 0.55546]).
• Caicedo-style performance tercile clustering yields r = 0.7838, R² = 0.5772, whereas unclustered
  population analysis on the same data yields r = 0.3824, R² = 0.1449.

LEVEL 2 — SUPPORTED DEVELOPMENT EVIDENCE
• Resting-state EEG features contain measurable predictive information regarding subsequent MI aptitude
  during model development.
• Individual alpha frequency metrics provide modest incremental predictive value over relative PSD alone
  (ΔR² = +0.0188).
• Graph neural networks (GCN, GAT, RGCN) underperformed regularized tabular baselines under the present
  sample-size and training regime.
• Development analyses were consistent with substantial range restriction in the middle-aptitude subgroup.

LEVEL 3 — EXPLORATORY EVIDENCE (MUST BE EXPLICITLY LABELED AS EXPLORATORY)
• Sensorimotor intra-network alpha wPLI correlated r ≈ 0.50 with composite aptitude.
• Cleaned Phase Slope Index features showed an effector-dependent interaction (paired t p = 0.0259,
  sign-flip p = 0.0108), providing a positive increment for hand MI (ΔR² = +0.0750, p = 0.0872 NS)
  while degrading foot MI prediction (ΔR² = -0.0627).
• Resting-state EEG shows development-stage potential for coarse pre-screening triage (AUC ≈ 0.75).
• No detectable incremental value was observed from dynamic connectivity under the 2-minute protocol.

LEVEL 4 — PLAUSIBLE INTERPRETATIONS (MUST BE LABELED AS HYPOTHESES / INTERPRETATIONS)
• Hand and foot motor imagery may engage distinct somatotopically organized sensorimotor networks.
• Attenuation on the sealed cohort may be driven by a combination of finite sampling variance,
  measurement noise, and middle-performer ranking instability.
• High parameter counts relative to training subjects may have hindered graph neural network optimization.
• Psychometric attenuation formula (r_ref ≈ 0.785) provides a theoretical reference frame for expected noise.

LEVEL 5 — STRICTLY PROHIBITED (DO NOT CLAIM UNDER ANY CIRCUMSTANCES)
❌ "The model is validated for individual prediction."
❌ "Resting-state EEG can reliably replace active motor-imagery calibration."
❌ "Resting connectivity causes motor-imagery BCI performance."
❌ "GNN failure was caused by catastrophic oversmoothing or parameter-to-sample bottleneck."
❌ "Range restriction fully explains the sealed cohort attenuation."
❌ "Dynamic connectivity is useless or conclusively refuted in BCI."
❌ "Caicedo et al. was invalid, fraudulent, or an artifact."
❌ "The sealed-test result confirms the development estimate or proves out-of-sample generalization."
❌ "Prompt 5B Task-2 directed connectivity is statistically significant or trend-level significant."
====================================================================================================
```

---

## 10. Recommended Section-by-Section Structure

### Section I: Introduction
- **Content to Include**:
  - The BCI calibration challenge: 30–45 minutes of fatiguing repetitive trials required to calibrate CSP spatial filters.
  - The central research question: Can pre-task resting EEG predict subsequent continuous decoding performance?
  - The continuous regression paradigm vs arbitrary binary performer thresholds.
  - Preview of findings: Positive development association ($r = 0.4394$), modest incremental connectivity variance ($\Delta R^2 = +0.0372$), but substantial attenuation under sealed-cohort evaluation ($r = 0.2443$).
- **Experiments**: Overview of 3-tier structure ($N=109$ exploratory, $N=80$ development, $N=29$ sealed).
- **Figures**: Figure 1 (Complete Pipeline Schematic).
- **Content to Exclude**: Grand strategic pitches, four publication pillars, or claims of proven calibration replacement.

### Section II: Related Work
- **Content to Include**:
  - Prior studies using resting EEG power (mu/beta rhythms) and connectivity (PLV, wPLI) to predict BCI aptitude.
  - The widespread reliance on binary classification and post-hoc thresholding.
  - The Caicedo-Acosta et al. (2021) study and performance-tier clustering.
  - Recent applications of Graph Neural Networks to EEG connectivity.
- **Content to Exclude**: Personal criticisms or hostile rhetoric against prior authors.

### Section III: Materials and Methods
- **Content to Include**:
  - Dataset description: PhysioNet EEGMMIDB, 109 subjects, 64 scalp electrodes, 160 Hz.
  - Preprocessing protocol: 60 Hz notch filtering, 1–40 Hz zero-phase FIR bandpass filtering, 2.0s non-overlapping epochs, $\pm 100\,\mu\text{V}$ rejection.
  - **Honest Preprocessing Disclosure**: Transparent statement that while Infomax ICA was fitted, zero components were removed across the cohort because EEGMMIDB lacks dedicated bipolar EOG/ECG electrodes and proxy channels were not designated.
  - Separation of baseline runs: Run R01 (60s Eyes Open) and Run R02 (60s Eyes Closed).
  - MI event extraction and CSP+LDA decoding across Runs 4, 8, 12 (Task 2: Hand MI) and Runs 6, 10, 14 (Task 4: Foot MI).
- **Tables**: Table 1 (Dataset Demographics and Cohort Split Allocation).

### Section IV: Experimental Design & Evaluation Protocol
- **Content to Include**:
  - Cohort partitioning: Stratified split into $N=80$ Development and $N=29$ Sealed-Test cohorts (seed 42).
  - Target construct validation: Task 2 and Task 4 split-half reliabilities, cross-task correlation ($r = 0.5173$), and composite target definition ($0.5 \times [\text{Task 2} + \text{Task 4}], r_{SB} = 0.8920$).
  - Feature representations: 640D relative PSD, IAF summary metrics (Set C, 643D), and 128D wPLI node strength.
  - Model architectures: Random Forest (100 trees, depth 5, max_features='sqrt') and Ridge regression ($\alpha \in [10^{-3}, 10^5]$).
  - Statistical framework: Intact-row permutation testing, paired Wilcoxon signed-rank tests, and 10,000 bootstrap confidence intervals.
- **Figures**: Figure 2 (Cross-Task Construct Validity Scatter Plot).
- **Tables**: Table 2 (Feature Space Comparison Benchmark).

### Section V: Results
- **Subsection V-A: Target Reliability and Construct Structure**:
  - Split-half reliabilities: Task 2 ($0.7908$), Task 4 ($0.8586$), Composite ($0.8920$).
  - Disattenuated correlation $r = 0.6277$ ($39.4\%$ shared reliable variance, $60.6\%$ task-specific variance).
- **Subsection V-B: Development Cohort Predictive Benchmark ($N=80$)**:
  - Locked Random Forest Set C: pooled OOF $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018, \text{RMSE} = 0.1279, p = 0.0000455$.
  - Ridge Set C reference: $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$.
  - Mean fold cross-validation consistency: $r = 0.4803 \pm 0.0906, R^2 = 0.1769 \pm 0.0864, \text{MAE} = 0.1018 \pm 0.0138$.
- **Subsection V-C: Spectral vs. Functional Connectivity Commonality**:
  - Commonality variance partitioning: Unique spectral $= 52.8\%$, Unique connectivity $= 15.6\%$ ($\Delta R^2 = +0.0372, p = 0.0210$), Shared $= 31.6\%$.
  - Absolute error evaluation: Paired Wilcoxon $W = 1348.0, p = 0.0960$ (NS), showing connectivity did not reliably reduce subject-level error.
- **Subsection V-D: Evaluation of Graph Neural Networks**:
  - GCN ($R^2 = -0.3779$), GAT ($R^2 = -0.1369$), RGCN ($R^2 = -0.4397$). Tabular models strictly outperform deep graph models.
- **Subsection V-E: Methodological Sensitivity in Prior Literature (Caicedo Reproduction)**:
  - Within-tier reproduction ($r = 0.7838, R^2 = 0.5772$) vs unclustered population ($r = 0.3824, R^2 = 0.1449$). Demonstrating that performance-based clustering inflates apparent fit.
- **Subsection V-F: Locked Sealed-Test Generalization ($N=29$)**:
  - One-shot evaluation: $r = 0.244293$ ($p = 0.20155$), $R^2 = 0.031828$, $\text{MAE} = 0.135289$, $\text{RMSE} = 0.154786$.
  - 10,000-bootstrap CI for $r$: $[-0.15139, 0.55546]$. Robust out-of-sample generalization was not established.
- **Figures**:
  - Figure 3 (Commonality Variance Decomposition Bar Chart)
  - Figure 4 (Locked Sealed-Test Generalization Scatter Plot)
  - Figure 5 (Stratification Sensitivity Caicedo Reproduction Scatter Plot)
- **Tables**:
  - Table 3 (Model Architecture Benchmark)
  - Table 4 (Commonality Variance Partitioning Table)
  - Table 5 (Locked Sealed-Test Final Evaluation Table)
  - Table 6 (Methodological Sensitivity Comparison Table)

### Section VI: Exploratory Connectivity Analyses
- **Subsection VI-A: Topographic Sensorimotor Alpha Connectivity Phenotype**:
  - Regional correlations: Intra-sensorimotor alpha wPLI $r = 0.5015$; homologous interhemispheric wPLI $r = 0.4476$; C3-C4 $r = 0.3195$.
- **Subsection VI-B: Dynamic Functional Connectivity (dFC)**:
  - Sliding-window dFC added no detectable value ($\Delta R^2 \approx 0.0026$), constrained by the 2-minute baseline recording duration.
- **Subsection VI-C: Directed Connectivity / Phase Slope Index (Prompt 5B Condition C)**:
  - Task 2 (Hand MI): $\Delta R^2 = +0.0750$, sign-flip permutation $p = 0.0872$ (**did not reach conventional statistical significance**).
  - Task 4 (Foot MI): $\Delta R^2 = -0.0627$ (degraded).
  - Task interaction: paired $t(79) = 2.2712, p = 0.0259$; sign-flip $p = 0.0108$. Framed as an exploratory task-dependent predictive pattern.
- **Figures**: Figure 6 (Exploratory Directed Connectivity Interaction Plot).
- **Tables**: Table 7 (Directed Connectivity Performance Table).

### Section VII: Discussion
- Organized strictly around the Discussion Blueprint (see Section 11 below).
- Includes development screening analysis (AUC $\approx 0.75$) framed as coarse triage.

### Section VIII: Limitations
- **Sealed Cohort Sample Size**: $N=29$ yields broad estimation intervals ($[-0.15, 0.56]$) and only $\sim 26\%$ power for $r=0.25$.
- **Resting Recording Duration**: 2-minute baseline limits functional and dynamic connectivity estimation stability.
- **Preprocessing Constraints**: Absence of dedicated EOG leads precluded automated ICA ocular component subtraction.
- **Single-Site Dataset**: Lack of external multi-center validation.

### Section IX: Conclusion
- Concise summary: Resting-state EEG features provide modest predictive signal for continuous BCI aptitude during model development, but generalization attenuates substantially on unseen subjects. Resting-state screening is suitable for pre-calibration triage rather than fine-grained calibration replacement.

---

## 11. Discussion Blueprint

1. **Principal Finding**: Pre-task resting-state EEG contains a modest, statistically detectable association with subsequent continuous motor-imagery BCI performance during development ($r \approx 0.44, R^2 \approx 0.19$). However, this association attenuated substantially on an un-tampered, sealed holdout cohort ($r \approx 0.24, R^2 \approx 0.03$), with a confidence interval including zero.
2. **Development Evidence and Representation Hierarchy**: Relative spectral power dominates prediction ($52.8\%$ unique variance). Individual alpha frequency provides a small incremental gain ($\Delta R^2 = +0.0188$). Undirected functional connectivity provides modest unique explained variance in linear projection ($\Delta R^2 = +0.0372, p = 0.0210$), but does not detectably reduce subject-level absolute error ($p = 0.0960$).
3. **Sealed-Test Reality and Generalization Attenuation**: The attenuation from development to the sealed cohort is consistent with reduced ranking stability under unseen-subject evaluation. However, the sample size of $N=29$ does not permit the source of this discrepancy to be isolated; finite sampling variance, measurement noise, and cohort differences remain contributing factors.
4. **Connectivity Interpretation**: While regional sensorimotor alpha wPLI shows associative correlation with aptitude ($r \approx 0.45\text{--}0.50$), scalp EEG reflects volume-conducted mixed sensor projections. Claims of direct cortical causality must be rejected. Directed connectivity (PSI) exhibited an exploratory effector-specific interaction ($p = 0.0108$), but Task-2 incremental gain did not reach statistical significance ($p = 0.0872$).
5. **Architectural Lessons: Tabular Ensembles vs. Deep Graph Neural Networks**: Deep GNNs (GCN, GAT, RGCN) failed to generalize out-of-sample ($R^2 < 0$). In small-sample clinical neuroimaging ($N \le 100$), regularized tabular tree ensembles and linear models provide superior inductive bias compared to overparameterized neural networks.
6. **Reconciliation with Prior Literature**: Discrepancies with studies claiming $R^2 > 0.50$ (e.g., Caicedo-Acosta et al.) are methodological: performance-based subject clustering evaluates local within-tier fit ($R^2 = 0.5772$) rather than population-wide continuous generalization ($R^2 = 0.1449$).
7. **Practical Implications for BCI Calibration (Screening vs. Calibration)**: With an MAE of $10\%\text{--}13\%$, resting-state EEG cannot replace active task calibration or tune spatial filters. Its practical translational utility is confined to **coarse pre-screening triage** (AUC $\approx 0.75$) to identify potential non-responders ($< 50\%$) prior to fatiguing calibration sessions.
8. **Methodological Limitations**:
   - Small sealed test sample ($N=29$).
   - Short 2-minute resting-state baseline (60s EO + 60s EC).
   - Absence of dedicated bipolar EOG leads forcing reliance on static amplitude thresholding.
   - Attenuation bound ($r_{\text{ref}} \approx 0.785$) serves as a theoretical reference, not an empirical proof.
9. **Requirements for Future Research**:
   - Prospective, pre-registered multi-site trials with $\ge 5$-minute resting-state baselines.
   - Larger validation cohorts ($N \ge 100$ in held-out sets) to achieve adequate statistical power.
   - Standardized, unclustered continuous evaluation benchmarks to prevent circular literature claims.
