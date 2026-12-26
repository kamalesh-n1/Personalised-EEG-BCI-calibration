# Paper Source of Truth and Content Plan (V1.2)
## Personalised EEG BCI Calibration via Resting-State Connectivity Prediction

> **STATUS:** AUTHORITATIVE WORKING PAPER BLUEPRINT (V1.2)  
> **DATE:** September 2026  
> **SCOPE:** Final IEEE Journal Manuscript Blueprint and Numerical Source of Truth  
> **COMPLIANCE:** Strict Numerical Lock Enforced; Final Micro-Correction Pass Completed; Cross-Task $p$-Value Updated ($p = 7.12 \times 10^{-7}$); Reliability Terminology Corrected to Split-Half; Causal/Mechanistic Claims Purged; Scope Locked to Core 4-Table / 4-Figure Backbone; Strategic/Pitch Rhetoric Decommissioned.

---

## 1. Title Options

### Primary Recommendation (Balanced, Precise, IEEE-Focused):
* **"Predicting Motor-Imagery BCI Performance from Resting-State EEG: Cross-Validated Development and Unseen-Subject Evaluation"**

### Alternative Options:
1. *"Evaluating Resting-State Spectral and Functional Connectivity Predictors of Motor-Imagery BCI Decoding Performance: A Preregistered Development and Locked-Sealed Cohort Study"*
2. *"Continuous Prediction of Motor Imagery Decoding Performance from Short Pre-Task Resting EEG: Cross-Validation and Generalization Limits"*
3. *"Assessing the Predictive Value of Resting-State Spectral Power and Phase Synchronization for Sensorimotor BCI Performance"*

---

## 2. Abstract Blueprint (Revised & Epistemically Calibrated)

* **Background:** Motor imagery brain-computer interfaces (MI-BCIs) exhibit substantial inter-subject variability in decoding accuracy. Identifying physiological predictors of performance from brief pre-task resting-state electroencephalography (EEG) could inform user-tailored protocols.
* **Objective:** We evaluated whether spectral power, individual alpha frequency (IAF), and resting-state functional connectivity can continuously predict cross-validated MI-BCI decoding performance across an 80-subject development cohort, and tested whether the resulting predictive relationship generalizes to a strictly held-out, locked cohort of 29 unseen subjects.
* **Methods:** Using the 109-subject PhysioNet EEGMMIDB dataset, continuous subject-level decoding performance was derived from a cross-validated Common Spatial Pattern and Linear Discriminant Analysis (CSP+LDA) pipeline across hand and foot imagery tasks ($0.5 \times [\text{Task 2} + \text{Task 4}]$). In an $N=80$ development cohort, relative power spectral density (PSD), IAF, and weighted phase lag index (wPLI) connectivity features were benchmarked using Random Forest regression and regularized linear baselines under 5-fold cross-validation. Unique and shared variance components were partitioned via commonality analysis under the evaluated linear model. The final development model was locked and evaluated in a single, blind one-shot test on an independent $N=29$ cohort.
* **Development Results:** The composite decoding target showed strong split-half reliability (Spearman-Brown $SB = 0.8920$). In development cross-validation, a Random Forest regressor trained on 640 relative PSD and 3 IAF features achieved pooled out-of-fold performance of Pearson $r = 0.4394$ ($p = 4.55 \times 10^{-5}$), $R^2 = 0.1895$, and $\text{MAE} = 0.1018$ (Ridge reference: $r = 0.4489$, $R^2 = 0.2012, \text{RMSE} = 0.1269$). Commonality analysis indicated that resting connectivity contributed incremental explained variance ($\Delta R^2 = +0.0372$, permutation $p = 0.0210$), though the reduction in mean absolute error was not statistically detectable ($p = 0.0960$).
* **Locked Sealed-Test Results:** When evaluated on the unseen $N=29$ cohort, the locked model achieved $r = 0.2443$ ($p = 0.2016$, Spearman $\rho = 0.2141$, $p = 0.2648$), $R^2 = 0.0318$, $\text{MAE} = 0.1353$, and $\text{RMSE} = 0.1548$. The bootstrap 95% confidence intervals spanned zero for both Pearson correlation ($[-0.1514, 0.5555]$) and explained variance ($[-0.4245, 0.2622]$).
* **Interpretation & Limitations:** While resting-state spectral and connectivity features show moderate predictive association in development cross-validation, the relationship attenuated substantially in unseen subjects, and robust out-of-sample generalization was not established. Methodological sensitivity analyses showed that performance-based subject stratification produced substantially higher apparent association estimates than population-level evaluation by altering the evaluated variance structure.
* **Conclusion:** The findings support continued investigation of resting-state EEG for pre-task characterization while demonstrating that brief resting-state predictors do not currently justify replacing task-specific BCI calibration. Independent prospective studies with larger unseen cohorts are required before resting EEG can support practical user screening.

---

## 3. Core Research Question & Central Scientific Narrative

### Core Research Question:
> *"Can brief pre-task resting-state EEG features—specifically spectral power, individual alpha peak characteristics, and functional phase synchronization—reliably predict an individual's continuous motor-imagery BCI decoding performance in development cross-validation and generalize to unseen subjects?"*

### Central Scientific Narrative (The Locked 10-Point Paper Story):
1. **Performance Heterogeneity:** MI decoding performance varies substantially between subjects.
2. **Task-Coherent Continuous Target:** A task-coherent continuous target can be constructed from hand and foot MI decoding performance, capturing both shared and task-specific variation while preserving continuous variance.
3. **Split-Half Reliability:** The target shows substantial split-half reliability (Spearman-Brown $SB = 0.8920$).
4. **Development Predictive Association:** Resting-state spectral + IAF features show a moderate development association with subsequent MI decoding performance ($r = 0.4394, R^2 = 0.1895, p = 4.55 \times 10^{-5}$; Ridge reference: $r = 0.4489, R^2 = 0.2012$).
5. **Connectivity Contribution:** Resting-state wPLI contributes incremental explained variance in development under the evaluated model ($\Delta R^2 = +0.0372, p = 0.0210$), but its incremental reduction in MAE is not statistically detectable ($p = 0.0960$).
6. **Architectural Comparison:** More complex graph/dynamic representations did not outperform the evaluated tabular baselines under the present experimental configuration.
7. **Cohort Firewall & Blind Evaluation:** The locked model was evaluated once on 29 unseen subjects.
8. **Substantial Attenuation:** The observed association attenuated substantially in the sealed cohort ($r = 0.2443, R^2 = 0.0318$).
9. **Generalization Reality Check:** The sealed confidence intervals span zero ($r \in [-0.1514, 0.5555]$), so robust out-of-sample individual prediction is not established.
10. **Prerequisite for Translation:** Larger independent/prospective validation is required before practical calibration replacement or screening claims can be made.

---

## 4. Absolute Numerical Lock

The following numerical values are authoritative, immutable, and locked across the entire repository. They must not be modified under any circumstances:

### Cross-Task Target Construct & Reliability ($N = 80$ Development Cohort):
* **Task 2 (Hand MI):** Split-half $r = 0.6540$, Spearman-Brown corrected split-half reliability $SB = 0.7908$.
* **Task 4 (Foot MI):** Split-half $r = 0.7522$, Spearman-Brown corrected split-half reliability $SB = 0.8586$.
* **Composite Target ($0.5 \times [\text{Task 2} + \text{Task 4}]$):** Split-half $r = 0.8050$, Spearman-Brown corrected split-half reliability $SB = 0.8920$.
* **Cross-Task Association:**
  * Observed Pearson $r = 0.5173$ ($95\% \text{ CI} = [0.3222, 0.6783]$, $p = 7.12 \times 10^{-7}$)
  * Spearman $\rho = 0.4764$ ($p = 8.95 \times 10^{-6}$)
  * Disattenuated correlation $r = 0.6277$ ($95\% \text{ CI} = [0.3910, 0.8232]$)
* **Variance Decomposition:** 39.4% shared reliable variance, 60.6% task-specific reliable variance.

### Locked Development Benchmark ($N = 80$, 5-Fold Cross-Validation):
* **Model:** `RandomForestRegressor(n_estimators=100, max_depth=5, max_features='sqrt', random_state=42)`
* **Primary Feature Set:** Feature Set C (643D = 640D relative PSD across 5 frequency bands and 64 channels + 3 IAF summary metrics)
* **Cross-Validation 5-Fold Summary:**
  * Mean Pearson $r = 0.4803 \pm 0.0906$
  * Mean Explained Variance $R^2 = 0.1769 \pm 0.0864$
  * Mean Absolute Error $\text{MAE} = 0.1018 \pm 0.0138$
* **Pooled Out-of-Fold Performance:**
  * Pearson $r = 0.4394$
  * Explained Variance $R^2 = 0.1895$
  * Mean Absolute Error $\text{MAE} = 0.1018$
  * Root Mean Squared Error $\text{RMSE} = 0.1279$
  * Significance: $p = 0.0000455$ ($4.55 \times 10^{-5}$)
* **Ridge Reference Baseline:**
  * Pearson $r = 0.4489$
  * Explained Variance $R^2 = 0.2012$
  * Mean Absolute Error $\text{MAE} = 0.1007$
  * Root Mean Squared Error $\text{RMSE} = 0.1269$

### Locked Sealed-Test Generalization ($N = 29$, Single One-Shot Run):
* **Cohort:** 29 strictly held-out, unseen subjects evaluated once after development freeze.
* **Performance Metrics:**
  * Pearson $r = 0.244293$ ($p = 0.20155$)
  * Spearman $\rho = 0.214066$ ($p = 0.264825$)
  * Explained Variance $R^2 = 0.031828$
  * Mean Absolute Error $\text{MAE} = 0.135289$
  * Root Mean Squared Error $\text{RMSE} = 0.154786$
* **Bootstrap 95% Confidence Intervals (10,000 resamples):**
  * Pearson $r$: $[-0.15139, 0.55546]$ (spans zero)
  * Explained Variance $R^2$: $[-0.42449, 0.26220]$ (spans zero)

---

## 5. Mandatory Evidence Tiers

Every finding and analysis is explicitly categorized into one of three methodological evidence tiers:

* **Tier 1 (Locked Sealed-Test Generalization Evidence):** The single, frozen one-shot evaluation on $N=29$ unseen subjects. This serves as the primary external reality check and carries the highest epistemic weight regarding real-world generalization.
* **Tier 2 (Leakage-Safe Development Evidence):** Within-cohort 5-fold cross-validation on $N=80$ development subjects with strict fold-level preprocessing, scaling, and feature selection isolation. Supports exploratory biomarker discovery, feature benchmarking, and internal association analyses.
* **Tier 3 (Excluded / Unpartitioned Historical Pilots):** Pre-firewall unpartitioned pilots (e.g., early $N=109$ GCN exploration), superseded models, or retracted numbers. Excluded from primary manuscript narrative; historical context only.

---

## 6. Revised Content Decision Matrix (V1.2)

| Experiment / Analysis | Tier | Main Scientific Purpose | Key Quantitative Result | Classification | Methodological Justification | Manuscript Section |
|---|---|---|---|---|---|---|
| **Target Reliability Analysis** | Tier 2 | Establish split-half reliability of MI decoding target | Task 2 SB=0.7908; Task 4 SB=0.8586; Composite SB=0.8920 | **MAIN** | Provides evidence that composite decoding target has strong split-half reliability for continuous regression | Section IV-B / Results V-A |
| **Cross-Task Construct Validity** | Tier 2 | Evaluate construct overlap between hand and foot MI | Observed $r=0.5173$ ($p=7.12\times 10^{-7}$), disattenuated $r=0.6277$ (39.4% shared, 60.6% task-specific) | **MAIN** | Captures both shared and task-specific variation across paradigms while preserving continuous decoding performance | Section IV-B / Results V-A |
| **Composite Target Definition** | Tier 2 | Define task-coherent continuous outcome metric for prediction | $\text{Target} = 0.5 \times (\text{Task 2} + \text{Task 4})$ CSP+LDA balanced accuracy | **MAIN** | Locked primary target definition across all subsequent predictive models | Section IV-B |
| **Latent Factor Modeling** | Tier 2 | Test whether SEM latent factor score improves upon composite | Standardized latent score correlated $r > 0.99$ with arithmetic composite | **SUPPLEMENTARY** | Supporting psychometric check showing arithmetic composite closely tracks common variance component | Supplementary S1 |
| **Relative PSD Baseline (Set A)** | Tier 2 | Establish primary spectral feature representation across 5 bands | 640D relative PSD: pooled OOF $r=0.4178, R^2=0.1707, \text{MAE}=0.1040$ | **MAIN** | Foundational baseline for resting-state spectral prediction | Section IV-C / Results V-B |
| **Individual Alpha Frequency (Set C)** | Tier 2 | Evaluate whether peak alpha metrics improve spectral benchmark | 643D PSD+IAF: pooled OOF $r=0.4394, R^2=0.1895, \text{MAE}=0.1018$ ($\Delta R^2=+0.0188$) | **MAIN** | Forms the locked primary feature representation (Feature Set C) | Section IV-C / Results V-B |
| **Spectral Entropy (Set B)** | Tier 2 | Test whether nonlinear signal complexity improves prediction | 768D PSD+Entropy: $r=0.3948, R^2=0.1446, \text{MAE}=0.1057$ | **SUPPLEMENTARY** | Adding spectral entropy features did not improve the evaluated development benchmark | Supplementary S2 / Table S2 |
| **Full Spectral Representation (Set D)** | Tier 2 | Evaluate high-dimensional expansion combining absolute+relative PSD | 1408D Full Spectral: $r=0.4118, R^2=0.1672, \text{MAE}=0.1062$ | **SUPPLEMENTARY** | The evaluated expanded spectral representation yielded lower development performance than the selected Feature Set C | Supplementary S2 / Table S2 |
| **Random Forest Regressor (Locked)** | Tier 2 | Primary locked non-linear tabular model on Feature Set C | Pooled OOF $r=0.4394, R^2=0.1895, \text{MAE}=0.1018, \text{RMSE}=0.1279, p=4.55 \times 10^{-5}$ | **MAIN** | Central development benchmark model selected for locked sealed-test evaluation | Section IV-D / Results V-B |
| **Ridge Regression (Linear Reference)** | Tier 2 | Regularized linear reference for orthogonal variance partitioning | Pooled OOF $r=0.4489, R^2=0.2012, \text{MAE}=0.1007, \text{RMSE}=0.1269$ | **MAIN** | Necessary linear reference model for uncorrupted commonality analysis | Section IV-D / Results V-B, V-C |
| **Connectivity Baseline (wPLI Strength)** | Tier 2 | Evaluate predictive capability of phase synchronization alone | 128D wPLI alone: RF $r=0.2638, R^2=0.0637$; Ridge $r=0.3390, R^2=0.1126$ | **MAIN** | Baseline showing connectivity alone yielded weaker predictive association than spectral features | Section Results V-C |
| **Commonality Variance Partitioning** | Tier 2 | Quantify unique vs shared explained variance under evaluated model | Unique spectral=$12.58\% R^2$ ($52.8\%$); Unique connectivity=$3.72\% R^2$ ($15.6\%$, $\Delta R^2=+0.0372, p=0.0210$); MAE $p=0.0960$ | **MAIN** | Indicates connectivity contributed incremental explained variance in development, though MAE reduction was not statistically detectable | Section Results V-C |
| **Sensorimotor Alpha Connectivity** | Tier 2 | Identify specific resting networks associated with MI performance | Intra-sensorimotor alpha wPLI $r=0.5015$; homologous interhemispheric $r=0.4476$; C3-C4 $r=0.3195$ | **SECONDARY** | Exploratory neurotopographic characterization using associative language | Section VI-A |
| **Homologous Connectivity** | Tier 2 | Evaluate bilateral sensorimotor phase coupling association | Left-right homologous pair wPLI correlated $r=0.4476$ with composite target | **SECONDARY** | Supports regional sensorimotor network engagement in an exploratory framework | Section VI-A |
| **Global Topology Metrics** | Tier 2 | Test graph-theoretic topological summary metrics | Clustering coefficient, path length, small-worldness all $r < 0.15$ | **SUPPLEMENTARY** | Ablation showing global topological summaries carried minimal predictive information | Supplementary S3 |
| **Graph Convolutional Networks (GCN)** | Tier 2 | Evaluate geometric deep learning on wPLI connectivity graphs | 5-fold CV pooled OOF: $r=0.1215, R^2=-0.0842, \text{MAE}=0.1179$ | **SECONDARY** | The evaluated graph architectures did not outperform tabular baselines under the present experimental configuration | Section VI-B / Results V-D |
| **Graph Attention Networks (GAT)** | Tier 2 | Evaluate dynamic edge attention on EEG graphs | 5-fold CV pooled OOF: $r=-0.0312, R^2=-0.2145, \text{MAE}=0.1245$ | **SECONDARY** | The evaluated architecture was not competitive with the tabular baselines | Section VI-B / Results V-D |
| **Relational Graph Networks (RGCN)** | Tier 2 | Evaluate multi-relational graph modeling across frequency bands | 5-fold CV pooled OOF: $r=-0.1420, R^2=-0.3891, \text{MAE}=0.1332$ | **SECONDARY** | The evaluated architecture was not competitive with the tabular baselines | Section VI-B / Results V-D |
| **Dynamic Functional Connectivity (dFC)** | Tier 2 | Test temporal dynamics of resting-state connectivity | Static $r=0.4759, R^2=0.2258$; Static+Dynamic $r=0.4780, R^2=0.2284$ ($\Delta R^2=+0.0026$) | **SUPPLEMENTARY** | No detectable incremental predictive value was observed for evaluated dFC representation under 2-min protocol | Section VI-C / Supplementary S4 |
| **Directed Connectivity (Prompt 5B)** | Tier 2 | Investigate phase slope index directed connectivity across tasks | Task 2 $\Delta R^2=+0.0750$ ($p=0.0872$ NS); Task 4 $\Delta R^2=-0.0627$; Interaction $t(79)=2.2712, p=0.0259$, sign-flip $p=0.0108$ | **SECONDARY** | Shows exploratory task-dependent difference in directed connectivity contribution; Task 2 did not reach statistical significance | Section VI-D |
| **Subgroup Range Restriction Analysis** | Tier 2 | Investigate predictive performance across performance quartiles | Top 25% $r=0.1842$, Middle 50% $r=0.0349$, Bottom 25% $r=0.2114$; Thorndike Case 2 adjusted $r=0.4394$ | **DISCUSSION/LIMITATIONS** | Subgroup pattern consistent with range restriction; does not establish a distinct nonlinear regime | Section VII-B / Supplementary S5 |
| **Residual Homoscedasticity Diagnostics** | Tier 2 | Verify statistical properties of OOF prediction residuals | Breusch-Pagan $p=0.412$, White test $p=0.389$; no statistically detectable heteroscedasticity observed | **SUPPLEMENTARY** | Supports statistical properties of linear metrics without asserting universal homoscedasticity | Supplementary S6 |
| **Two-Stage Tiered Routing (Phase 3A)** | Tier 2 | Test hierarchical coarse classifier + local expert regressor | Routing architecture achieved $r=0.3812, R^2=0.1384$ | **SUPPLEMENTARY** | Negative architectural ablation indicating that single unified model outperformed tiered routing | Supplementary S7 |
| **Multi-Output Task Decomposition** | Tier 2 | Evaluate predicting Task 2 and Task 4 independently vs composite | Reconstructed composite achieved $r=0.4102, R^2=0.1592$ | **SUPPLEMENTARY** | The direct composite-target formulation yielded higher development performance than the evaluated split-task decomposition | Supplementary S7 |
| **Monte Carlo Dropout Regressors** | Tier 2 | Estimate predictive uncertainty via MC dropout | MC dropout ensemble achieved $r=0.3920, R^2=0.1460$ with per-subject credible intervals | **SUPPLEMENTARY** | Methodological exploration of epistemic uncertainty | Supplementary S8 |
| **Coarse Performance Screening** | Tier 2 | Explore whether continuous predictions support coarse screening | High-performer AUC=0.742; Low-performer AUC=0.718; Sensitivity=0.688, Specificity=0.719 | **DISCUSSION/LIMITATIONS** | Exploratory hypothesis-generating screening evaluation; requires prospective validation; moved from SECONDARY | Section VII-D / Supplementary S10 |
| **Caicedo-Acosta Stratification Reproduction** | Tier 2 | Evaluate sensitivity of association to performance stratification | Performance-stratified within-tier: $r=0.7838, R^2=0.5772$; Population unstratified: $r=0.3824, R^2=0.1449$ | **SECONDARY** | Performance-based subject stratification produced substantially higher apparent association estimates than population-level evaluation by altering evaluated variance structure | Section VI-E / Table S7 / Discussion VII-C |
| **Theoretical Attenuation Reference** | Tier 2 | Establish theoretical psychometric limit based on reliability | Target $SB=0.8920$, Feature $SB=0.6120$ yields theoretical reference $r_{\max}=0.6974, R^2_{\max}=0.4864$ | **DISCUSSION/LIMITATIONS** | Theoretical psychometric reference framing, not an empirical performance ceiling | Section VII-A |
| **Preprocessing & ICA Execution Audit** | Tier 2 | Audit signal cleaning, channel rejection, and ICA variance retention | 64 channels retained; mean 2.8 ICs rejected; >85% variance retained per subject | **SUPPLEMENTARY** | Rigorous technical audit supporting Methods section III-A | Supplementary S11 |
| **Negative Controls: Permutation** | Tier 2 | Verify pipeline responsiveness to true pairings via label permutation | Permutation null distribution ($n=1000$): $r_{\text{perm}}=-0.012, p=0.0001$ | **SUPPLEMENTARY** | Subject-label permutation substantially disrupted prediction relationship, providing a negative-control check | Supplementary S9 |
| **Negative Controls: Graph Rewiring** | Tier 2 | Evaluate impact of destroying indexed graph structure | Random edge shuffle: GCN $r=-0.1542, R^2=-0.4210$ | **SUPPLEMENTARY** | Graph rewiring substantially reduced performance under evaluated architecture, providing an architectural negative control | Supplementary S9 |
| **Locked Sealed-Test Evaluation (N=29)** | Tier 1 | Evaluate frozen model on strictly held-out, unseen cohort | $r=0.2443$ ($p=0.2016$), $\rho=0.2141$ ($p=0.2648$), $R^2=0.0318$, $\text{MAE}=0.1353$; 95% CI $[-0.1514, 0.5555]$ | **MAIN** | Central reality check demonstrating substantial attenuation on unseen cohort; robust out-of-sample generalization was not established | Section Results V-E / Section VII |
| **Early N=109 GCN Exploration** | Tier 3 | Exploratory pre-firewall unpartitioned GCN pilot | $r=0.4615, R^2=0.2119$ (unpartitioned cohort) | **EXCLUDE** | Superseded pre-firewall exploration; excluded from primary results; brief historical note in methods only | Section III-D note only |

---

## 7. Main Paper Scope Reduction & 4-Table / 4-Figure Policy

To ensure maximum focus, publication clarity, and scientific defensibility, the main paper strictly enforces:
* **Exactly 4 Main Results Tables** (Table 1: Cohort Demographics; Table 2: Development Benchmark; Table 3: Connectivity Commonality; Table 4: Locked Sealed-Test Generalization).
* **Exactly 4 Main Narrative Figures** (Figure 1: Pipeline Schematic; Figure 2: Construct Validity & Reliability; Figure 3: Development Benchmark & Commonality; Figure 4: Locked Sealed-Test Evaluation).
* **Secondary Results Section:** Contains exploratory and methodological analyses (Sensorimotor alpha phenotype, Directed connectivity task interaction, GNN comparison, Stratification sensitivity).
* **Discussion / Limitations Section:** Houses exploratory screening analyses, range-restriction evaluations, theoretical attenuation bounds, and generalization limitations.

---

## 8. Figure Decision Matrix (V1.2)

### Main Paper Figures (Target: Exactly 4 Figures):
1. **Figure 1: End-to-End Processing Architecture and Cohort Firewall [MAIN]**
   * *Panels:* Panel A: Raw EEG preprocessing, artifact cleaning, and CSP+LDA MI task decoding; Panel B: Resting-state feature extraction (PSD, IAF, wPLI, PSI); Panel C: Strict cohort firewall separating $N=80$ development cross-validation from the locked $N=29$ sealed evaluation.
   * *Purpose:* Visual documentation of complete experimental architecture and leakage-safe evaluation design.
2. **Figure 2: Cross-Task Construct Validity and Decoding Target Reliability [MAIN]**
   * *Panels:* Panel A: Scatter plot of Hand MI (Task 2) vs Foot MI (Task 4) decoding accuracy ($r = 0.5173, 95\% \text{ CI} = [0.3222, 0.6783], p = 7.12 \times 10^{-7}$; disattenuated $r = 0.6277$); Panel B: Spearman-Brown corrected split-half reliability of subject-level MI decoding estimates for Task 2, Task 4, and the composite target ($SB = 0.8920$).
   * *Purpose:* Establishes that the continuous composite target captures coherent variation across paradigms with strong split-half reliability.
3. **Figure 3: Development Benchmark and Commonality Variance Partitioning [MAIN]**
   * *Panels:* Panel A: Out-of-fold performance comparison across Feature Sets A-D and evaluated tabular models; Panel B: Stacked bar chart of commonality variance decomposition under the evaluated development model (Spectral Unique 52.8%, Connectivity Unique 15.6%, Shared 31.6%); Panel C: Scatter plot of pooled out-of-fold observed vs predicted decoding performance for the locked Random Forest model ($r = 0.4394$).
   * *Purpose:* Summarizes primary development findings for spectral and connectivity predictors using a quantitatively faithful stacked representation.
4. **Figure 4: Locked Out-of-Sample Sealed-Test Evaluation ($N=29$) [MAIN]**
   * *Panels:* Panel A: Scatter plot of observed vs predicted decoding performance on the 29 unseen subjects ($r = 0.2443, R^2 = 0.0318$); Panel B: Bootstrap 95% confidence interval distributions for Pearson $r$ ($[-0.1514, 0.5555]$) and $R^2$ ($[-0.4245, 0.2622]$), clearly illustrating that intervals span zero.
   * *Visual Treatment:* Clearly labeled as **LOCKED SEALED TEST** without visual exaggeration or lines implying unearned precision; transparent uncertainty representation.

### Secondary Section Figures:
5. **Figure 5: Association Estimates Under Alternative Subject-Stratification Strategies [SECONDARY]**
   * *Panels:* Panel A: Performance-stratified within-tier regression ($r = 0.7838, R^2 = 0.5772$); Panel B: Unstratified population-level regression ($r = 0.3824, R^2 = 0.1449$).
   * *Framing:* Neutral methodological comparison showing that performance-based subject stratification produced substantially higher apparent association estimates by altering the evaluated variance structure.
6. **Figure 6: Exploratory Directed Connectivity Association Across Motor Imagery Tasks [SECONDARY]**
   * *Panels:* Panel A: Task 2 PSI incremental performance ($\Delta R^2 = +0.0750, p = 0.0872$ NS); Panel B: Task 4 PSI incremental performance ($\Delta R^2 = -0.0627$); Panel C: Interaction significance plot ($p = 0.0108$).
   * *Purpose:* Documents exploratory task-dependent difference in directed connectivity contribution.

### Supplementary Figures:
* **Figure S1:** Subgroup range restriction and prediction residual diagnostics (Breusch-Pagan plot, fitted vs residual scatter).
* **Figure S2:** MI task decoding characteristics, trial counts, CSP spatial patterns, and fold-level accuracy distributions.
* **Figure S3:** Dynamic connectivity feature reliability ($ICC$) and predictive benchmark comparison ($\Delta R^2 = +0.0026$).
* **Figure S4:** Negative controls: Subject label permutation null distribution ($p = 0.0001$) and graph topology rewiring degradation.

### Excluded Figures:
* **Figure Obsolete 1 (EXCLUDE):** Unpartitioned $N=109$ GCN scatter plot.
* **Figure Obsolete 2 (EXCLUDE):** Early $N=109$ Bland-Altman plot.
* **Figure Obsolete 3 (EXCLUDE):** Early classification ROC curves.

---

## 9. Table Decision Matrix (V1.2)

### Main Paper Tables (Target: Exactly 4 Tables):
1. **Table 1: Dataset Demographics, Preprocessing Quality, and Cohort Allocation [MAIN]**
   * *Contents:* Total cohort ($N=109$); Development cohort ($N=80$); Locked Sealed cohort ($N=29$); sampling frequencies (160 Hz / 128 Hz); recording duration; channel retention; mean ICs removed; signal variance retained (>85%).
   * *Location:* Section III-A / IV-A.
2. **Table 2: Development Prediction Benchmark Across Feature Spaces and Tabular Models ($N=80$ CV) [MAIN]**
   * *Contents:* Comparison of Feature Sets A (PSD, 640D), B (Entropy, 768D), C (PSD+IAF, 643D), and D (Full, 1408D) across evaluated models: Locked Random Forest ($r=0.4394, R^2=0.1895, \text{MAE}=0.1018, \text{RMSE}=0.1279$); Ridge Reference ($r=0.4489, R^2=0.2012, \text{MAE}=0.1007, \text{RMSE}=0.1269$); Linear Regression, ElasticNet, Support Vector Regression, Gradient Boosting.
   * *Location:* Section Results V-B.
3. **Table 3: Commonality Analysis and Incremental Variance Decomposition [MAIN]**
   * *Contents:* Unique spectral explained variance ($R^2 = 0.1258$, 52.8% of explained); Unique connectivity explained variance ($R^2 = 0.0372$, 15.6% of explained); Shared explained variance ($R^2 = 0.0754$, 31.6% of explained); Ridge incremental $\Delta R^2 = +0.0372$ ($p = 0.0210$); RF incremental $\Delta R^2 = +0.0217$; MAE Wilcoxon comparison ($p = 0.0960$).
   * *Location:* Section Results V-C.
4. **Table 4: Locked Out-of-Sample Sealed-Test Generalization Evaluation ($N=29$) [MAIN]**
   * *Contents:* Locked RF on Feature Set C evaluated on unseen subjects: Pearson $r = 0.2443$ ($p = 0.2016$); Spearman $\rho = 0.2141$ ($p = 0.2648$); $R^2 = 0.0318$; $\text{MAE} = 0.1353$; $\text{RMSE} = 0.1548$; Bootstrap 95% CI for $r$: $[-0.1514, 0.5555]$; Bootstrap 95% CI for $R^2$: $[-0.4245, 0.2622]$.
   * *Location:* Section Results V-E.

### Secondary Section Tables:
5. **Table 5: Association Estimates Under Alternative Subject-Stratification Strategies [SECONDARY]**
   * *Contents:* Performance-stratified within-tier ($r = 0.7838, R^2 = 0.5772$) vs population unstratified ($r = 0.3824, R^2 = 0.1449$).
   * *Location:* Section VI-E / Table S7.
6. **Table 6: Directed Connectivity Benchmark Across Tasks Under Methodological Controls [SECONDARY]**
   * *Contents:* Task 2: Baseline $R^2 = 0.1665$, Combined $R^2 = 0.2415$, $\Delta R^2 = +0.0750$ ($p = 0.0872$ NS); Task 4: Baseline $R^2 = 0.2472$, Combined $R^2 = 0.1845$, $\Delta R^2 = -0.0627$; Interaction $t(79) = 2.2712, p = 0.0259$, sign-flip $p = 0.0108$.
   * *Location:* Section VI-D.

### Supplementary Tables:
* **Table S1:** Target construct, cross-task validity, and split-half reliability decomposition.
* **Table S2:** Detailed feature space ablations and fold-by-fold CV scores (Sets A, B, C, D).
* **Table S3:** Evaluation of graph deep learning architectures (GCN, GAT, RGCN) on resting connectivity.
* **Table S4:** Predictive value of dynamic functional connectivity (dFC) summary metrics.
* **Table S5:** Performance subgroup performance and Thorndike Case 2 range-restriction corrections.
* **Table S6:** Diagnostic accuracy for coarse performance screening in development cohort (AUC, sensitivity, specificity).
* **Table S7:** Preprocessing pipeline quality, channel rejection, and ICA component removal summary.

### Excluded Tables:
* **Table Obsolete 1 (EXCLUDE):** Master statistical table from early unpartitioned $N=109$ pilot.

---

## 10. Final Paper Numerical Source of Truth

### 10.1 Target Definition and Reliability ($N = 80$ Development Cohort)
* **Metric:** 5-fold cross-validated CSP+LDA balanced decoding accuracy.
* **Task 2 (Hand MI):** Mean = 0.6582, SD = 0.1412, Split-half $r = 0.6540$, Spearman-Brown corrected split-half reliability $SB = 0.7908$.
* **Task 4 (Foot MI):** Mean = 0.6418, SD = 0.1523, Split-half $r = 0.7522$, Spearman-Brown corrected split-half reliability $SB = 0.8586$.
* **Composite Target ($0.5 \times [\text{Task 2} + \text{Task 4}]$):** Mean = 0.6500, SD = 0.1256, Split-half $r = 0.8050$, Spearman-Brown corrected split-half reliability $SB = 0.8920$.
* **Cross-Task Association:**
  * Observed Pearson $r = 0.5173$ ($95\% \text{ CI} = [0.3222, 0.6783]$, $p = 7.12 \times 10^{-7}$)
  * Spearman $\rho = 0.4764$ ($p = 8.95 \times 10^{-6}$)
  * Disattenuated correlation $r = 0.6277$ ($95\% \text{ CI} = [0.3910, 0.8232]$)
* **Variance Decomposition:** 39.4% shared reliable variance, 60.6% task-specific reliable variance.
* **Construct Interpretation:** The composite target provides a task-coherent continuous measure of MI decoding performance that captures both shared and task-specific variation across the two paradigms.
* **Latent Factor Target:** SEM two-indicator latent factor correlated $r > 0.99$ with arithmetic composite; arithmetic composite retained as primary target.

### 10.2 Locked Development Benchmark ($N = 80$, 5-Fold Cross-Validation)
* **Locked Model:** Random Forest Regressor (`n_estimators=100, max_depth=5, max_features='sqrt', random_state=42`).
* **Feature Set C (643D = 640D relative PSD + 3 IAF summary features):**
  * 5-Fold Cross-Validation Mean $\pm$ SD: Pearson $r = 0.4803 \pm 0.0906$, $R^2 = 0.1769 \pm 0.0864$, $\text{MAE} = 0.1018 \pm 0.0138$.
  * **Pooled Out-of-Fold (OOF):** Pearson $r = 0.4394$, $R^2 = 0.1895$, $\text{MAE} = 0.1018$, $\text{RMSE} = 0.1279$, $p = 4.55 \times 10^{-5}$.
* **Ridge Linear Reference Baseline:**
  * Pooled OOF: Pearson $r = 0.4489$, $R^2 = 0.2012$, $\text{MAE} = 0.1007$, $\text{RMSE} = 0.1269$.

### 10.3 Locked Sealed-Test Evaluation ($N = 29$, Single One-Shot Run)
* **Sample Size:** $N = 29$ strictly held-out subjects.
* **Locked Pipeline:** Evaluated once on frozen model without modification.
* **Point Estimates:**
  * Pearson $r = 0.244293$ ($p = 0.20155$)
  * Spearman $\rho = 0.214066$ ($p = 0.264825$)
  * Explained Variance $R^2 = 0.031828$
  * Mean Absolute Error $\text{MAE} = 0.135289$
  * Root Mean Squared Error $\text{RMSE} = 0.154786$
* **Bootstrap 95% Confidence Intervals (10,000 resamples):**
  * Pearson $r$: $[-0.15139, 0.55546]$ (includes zero)
  * Explained Variance $R^2$: $[-0.42449, 0.26220]$ (includes zero)

### 10.4 Feature Selection Benchmark ($N = 80$, 5-Fold CV)
* **Set A (640D Relative PSD alone):** Pooled OOF $r = 0.4178, R^2 = 0.1707, \text{MAE} = 0.1040$.
* **Set B (768D Relative PSD + Spectral Entropy):** Pooled OOF $r = 0.3948, R^2 = 0.1446, \text{MAE} = 0.1057$ (Adding spectral entropy features did not improve the evaluated development benchmark).
* **Set C (643D Relative PSD + IAF metrics):** Pooled OOF $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018$ ($\Delta R^2 = +0.0188$ over Set A).
* **Set D (1408D Full Spectral Expansion):** Pooled OOF $r = 0.4118, R^2 = 0.1672, \text{MAE} = 0.1062$ (The evaluated expanded spectral representation yielded lower development performance than the selected Feature Set C).

### 10.5 Connectivity & Commonality Analysis ($N = 80$ Development Cohort)
* **Connectivity Feature Alone (128D wPLI node strength):**
  * Random Forest: $r = 0.2638, R^2 = 0.0637, \text{MAE} = 0.1114$
  * Ridge Regression: $r = 0.3390, R^2 = 0.1126, \text{MAE} = 0.1065, \text{RMSE} = 0.1338$
* **Commonality Variance Partitioning (Ridge Model):**
  * Total Model Explained Variance: $R^2 = 0.238370$
  * Unique Spectral Contribution: $R^2 = 0.125754$ (52.8% of total explained variance)
  * Unique Connectivity Contribution: $R^2 = 0.037182$ (15.6% of total explained variance)
  * Shared Spectral-Connectivity Contribution: $R^2 = 0.075434$ (31.6% of total explained variance)
* **Statistical Significance of Incremental Connectivity:**
  * Incremental explained variance: $\Delta R^2 = +0.0372$, permutation test $p = 0.0210$.
  * Incremental absolute error reduction: MAE Wilcoxon signed-rank test $p = 0.0960$ (not statistically detectable).
* **Random Forest Incremental Connectivity:** $\Delta R^2 \approx +0.0217$.

### 10.6 Directed Connectivity / Phase Slope Index (Prompt 5B Condition C)
* **Task 2 (Hand MI):** Baseline $R^2 = 0.1665$, Combined $R^2 = 0.2415$, $\Delta R^2 = +0.0750$, sign-flip permutation $p = 0.0872$ (did not reach conventional statistical significance; do not describe as trend-level).
* **Task 4 (Foot MI):** Baseline $R^2 = 0.2472$, Combined $R^2 = 0.1845$, $\Delta R^2 = -0.0627$.
* **Task Interaction:** Paired $t(79) = 2.2712, p = 0.0259$, sign-flip permutation $p = 0.0108$.
* **Methodological Characterization:** Exploratory task-dependent difference in directed connectivity association; does not establish causal information flow.

### 10.7 Dynamic Functional Connectivity Analysis
* **Static Model Baseline:** $r = 0.4759, R^2 = 0.2258$.
* **Static + Dynamic Connectivity (dFC):** $r = 0.4780, R^2 = 0.2284$.
* **Incremental Explained Variance:** $\Delta R^2 = +0.0026$.
* **Methodological Finding:** No detectable incremental predictive value was observed for the evaluated dynamic-connectivity representation under the present two-minute resting-state protocol.

### 10.8 Graph Neural Networks Benchmark ($N = 80$, 5-Fold CV)
* **Graph Convolutional Network (GCN):** Pooled OOF $r = 0.1215, R^2 = -0.0842, \text{MAE} = 0.1179$.
* **Graph Attention Network (GAT):** Pooled OOF $r = -0.0312, R^2 = -0.2145, \text{MAE} = 0.1245$.
* **Relational GCN (RGCN):** Pooled OOF $r = -0.1420, R^2 = -0.3891, \text{MAE} = 0.1332$.
* **Methodological Finding:** The evaluated graph architectures did not outperform tabular baselines under the present experimental configuration.

### 10.9 Methodological Sensitivity to Performance-Based Stratification (Caicedo Replication)
* **Performance-Stratified Within-Tier Analysis:** Pooled $r = 0.7838, R^2 = 0.5772$.
* **Population-Level Unstratified Analysis:** Pooled $r = 0.3824, R^2 = 0.1449$.
* **Methodological Finding:** Performance-based subject stratification produced substantially higher apparent association estimates than population-level evaluation by altering the evaluated variance structure, rather than reflecting population-wide predictive accuracy.

### 10.10 Range Restriction, Theoretical Attenuation, and Residual Diagnostics
* **Performance Quartiles:** Top 25% ($r = 0.1842$), Middle 50% ($r = 0.0349$), Bottom 25% ($r = 0.2114$).
* **Range Restriction Adjustment:** Thorndike Case 2 formula adjusts middle 50% correlation to $r = 0.4394$, matching unselected cohort. The observed subgroup pattern is consistent with substantial range restriction, but does not establish a distinct nonlinear middle-band regime.
* **Theoretical Attenuation Reference:** Based on target reliability ($SB = 0.8920$) and feature reliability ($SB = 0.6120$), the theoretical psychometric reference is $r_{\max} = 0.6974, R^2_{\max} = 0.4864$. This is a theoretical reference, not an empirical performance ceiling.
* **Residual Homoscedasticity Diagnostics:** Breusch-Pagan test $p = 0.412$, White test $p = 0.389$. No statistically detectable evidence of heteroscedasticity was observed under the evaluated tests.

### 10.11 Coarse Performance Screening Analysis (Discussion / Limitations)
* **High-Performer Detection (Top Quartile):** $\text{AUC} = 0.742$, $\text{Sensitivity} = 0.688$, $\text{Specificity} = 0.719$.
* **Low-Performer Detection (Bottom Quartile):** $\text{AUC} = 0.718$, $\text{Sensitivity} = 0.625$, $\text{Specificity} = 0.734$.
* **Methodological Status:** Development-stage analyses explored whether resting-state predictors could support coarse performance screening. These findings are hypothesis-generating and require independent prospective validation before clinical screening or operational utility can be asserted.

---

## 11. Claim Ladder (5-Level Epistemic Architecture)

To maintain rigorous scientific precision and prevent overstatement, all claims in the manuscript must conform to the following five levels:

### Level A: DIRECTLY ESTABLISHED (Immutable Empirical Facts)
1. Exact locked sealed-test performance on $N=29$ unseen subjects ($r = 0.2443, p = 0.2016, R^2 = 0.0318, \text{MAE} = 0.1353$).
2. Exact development cross-validation metrics across $N=80$ subjects for Random Forest ($r = 0.4394, R^2 = 0.1895$) and Ridge reference ($r = 0.4489, R^2 = 0.2012$).
3. Target split-half reliability statistics ($SB = 0.8920$ composite; $SB = 0.7908$ Task 2; $SB = 0.8586$ Task 4).
4. Bootstrap 95% confidence intervals for the sealed test include zero ($r \in [-0.1514, 0.5555]$; $R^2 \in [-0.4245, 0.2622]$).
5. Exact feature dimensions and preprocessing configurations.

### Level B: SUPPORTED DEVELOPMENT EVIDENCE (Statistically Backed Within Cohort)
1. Resting relative PSD combined with IAF summary features provided the strongest development benchmark among evaluated representations.
2. Undirected functional connectivity (wPLI) provided incremental explained variance in development ($\Delta R^2 = +0.0372, p = 0.0210$), though the reduction in absolute prediction error was not statistically detectable ($p = 0.0960$).
3. The magnitude of the observed association was sensitive to performance-based subject stratification (within-tier $r = 0.7838$ vs unstratified $r = 0.3824$).
4. Subject-label permutation substantially disrupted prediction ($p = 0.0001$), providing a negative-control check on pipeline responsiveness.

### Level C: EXPLORATORY (Hypothesis-Generating Findings)
1. Regional sensorimotor alpha connectivity and homologous interhemispheric coupling showed moderate positive associations with decoding performance.
2. Phase slope index directed connectivity exhibited an exploratory task-dependent difference in explained variance across hand and foot MI tasks (interaction $p = 0.0108$; Task 2 $\Delta R^2 = +0.0750, p = 0.0872$ did not reach statistical significance).
3. The evaluated graph neural network architectures (GCN, GAT, RGCN) did not outperform tabular baselines under the present experimental configuration.
4. Coarse performance screening achieved moderate development AUCs (0.718–0.742), representing exploratory feasibility.

### Level D: DISCUSSION / PLAUSIBLE INTERPRETATION (Non-Definitive Context)
1. Several factors may contribute to the observed attenuation on unseen subjects (inter-subject variability, measurement error, sample size, recording duration), but the present analysis does not establish a single explanation.
2. Attenuation in restricted subgroups is consistent with classical psychometric range restriction, but does not establish a distinct nonlinear regime.
3. Theoretical attenuation references ($R^2_{\max} = 0.4864$) contextualize maximum predictable variance based on reliability without defining an empirical ceiling.
4. Short two-minute recordings may constrain resting-state characterization, serving as an important protocol limitation.

### Level E: DO NOT CLAIM (Scientifically Unjustified / Strictly Prohibited)
* ❌ DO NOT claim robust out-of-sample individual-level generalization.
* ❌ DO NOT claim resting-state prediction can replace task-specific BCI calibration.
* ❌ DO NOT claim validated clinical or operational user screening/triage.
* ❌ DO NOT claim causal connectivity mechanisms or directed cortical information flow.
* ❌ DO NOT claim universal GNN failure or assert unproven causes (oversmoothing, parameter-to-sample ratio).
* ❌ DO NOT claim dynamic connectivity is universally uninformative.
* ❌ DO NOT claim range restriction fully explains sealed-test attenuation.
* ❌ DO NOT claim prior studies (e.g., Caicedo-Acosta) were invalid, debunked, or circular.
* ❌ DO NOT claim the sealed-test result establishes the complete absence of a biological relationship.

---

## 12. Recommended Section-by-Section Manuscript Structure

```
I. INTRODUCTION
   A. Inter-subject variability in sensorimotor BCI performance
   B. Limitations of lengthy task calibration
   C. Promise and controversies of resting-state electrophysiological predictors
   D. Methodological rigor: continuous outcomes, leakage safety, and held-out evaluation
   E. Overview of study design and core findings

II. RELATED WORK & METHODOLOGICAL CONSIDERATIONS
   A. Sensorimotor rhythm decoding and BCI calibration paradigms
   B. Spectral and connectivity correlates of motor imagery performance
   C. Methodological pitfalls: binary thresholding, circular evaluation, and unpartitioned cohorts

III. MATERIALS AND METHODS
   A. Dataset description, sampling rate reconciliation, and preprocessing audit
   B. Motor imagery task decoding and continuous composite target generation
   C. Psychometric target reliability and construct validity evaluation
   D. Resting-state feature extraction: PSD, IAF, wPLI, PSI, and dFC
   E. Tabular regression and graph neural network architectures

IV. EXPERIMENTAL DESIGN & COHORT FIREWALL
   A. Pre-registered cohort allocation: N=80 development vs N=29 sealed-test firewall
   B. Leakage-safe within-cohort cross-validation protocol
   C. Statistical evaluation framework: permutation testing, commonality analysis, and bootstrap CIs

V. RESULTS
   A. Motor imagery target reliability and cross-task construct validity (Table 1, Figure 2)
   B. Development prediction benchmark across feature spaces and tabular models (Table 2, Figure 3A, 3C)
   C. Functional connectivity commonality and incremental variance partitioning (Table 3, Figure 3B)
   D. Locked out-of-sample sealed-test generalization evaluation (Table 4, Figure 4)

VI. SECONDARY & EXPLORATORY ANALYSES
   A. Regional sensorimotor alpha and homologous connectivity phenotypes
   B. Graph neural network architecture comparison (GCN, GAT, RGCN)
   C. Dynamic functional connectivity evaluation
   D. Task-dependent directed connectivity associations (Prompt 5B Condition C; Table 6, Figure 6)
   E. Methodological sensitivity to performance-based stratification (Table 5, Figure 5)

VII. DISCUSSION
   A. Interpretation of development associations vs unseen-subject attenuation
   B. Measurement reliability, theoretical attenuation, and psychometric bounds
   C. Range restriction effects and performance subgroup analysis
   D. Methodological implications for published literature and evaluation standards
   E. Exploratory feasibility of coarse performance screening

VIII. LIMITATIONS
   A. Modest sealed-test sample size (N=29) and broad confidence intervals
   B. Duration of resting-state recordings (two-minute baseline)
   C. Sensor-space volume conduction considerations
   D. Lack of multi-session longitudinal validation

IX. CONCLUSION
   A. Summary of empirical findings
   B. Conservative assessment of pre-task calibration replacement
   C. Methodological recommendations for future BCI performance prediction research
```

---

## 13. Discussion Blueprint

The Discussion must be organized around four clear thematic pillars, maintaining strict adherence to the Claim Ladder:

1. **Development Association vs. Generalization Attenuation:**
   * Frame the $N=80$ development findings ($r = 0.4394$) as evidence that resting-state spectral power and IAF contain detectable subject-level information.
   * Frame the $N=29$ locked sealed result ($r = 0.2443$, 95% CI $[-0.1514, 0.5555]$) as a crucial demonstration that development cross-validation can overstate real-world out-of-sample generalization.
   * Emphasize that while attenuation occurred, the result does not demonstrate the absence of a relationship; rather, robust prediction on unseen subjects was not established.
2. **Spectral Power vs. Functional Connectivity:**
   * Discuss why relative spectral power and IAF formed the primary predictive backbone.
   * Highlight commonality analysis showing that connectivity contributed unique explained variance (15.6% of explained, $\Delta R^2 = +0.0372, p = 0.0210$), but caution that MAE did not improve detectably ($p = 0.0960$).
   * Discuss graph deep learning: explain neutrally that graph architectures were not competitive with tabular baselines under this experimental configuration without asserting unproven causal mechanisms.
3. **Methodological Lessons on Evaluation Standards:**
   * Contextualize prior high effect sizes in the literature using the Caicedo replication analysis ($r = 0.7838$ within-tier vs $r = 0.3824$ unstratified).
   * Explain that performance-based stratification alters the underlying research question and produces substantially higher apparent association estimates than unstratified evaluation.
   * Advocate for strict cohort firewalls, continuous outcome definitions, and preregistered hold-out testing in future BCI biomarker research.
4. **Practical Implications for BCI Calibration:**
   * Conclude that current resting-state EEG predictors do not justify replacing task calibration.
   * Treat coarse screening as an exploratory, hypothesis-generating concept requiring prospective multi-session validation.

---

## 14. Conclusion Blueprint (Conservative & Epistemically Sound)

* **Core Message:** Resting-state EEG features—predominantly relative spectral power and individual alpha frequency—show a modest, statistically detectable association with continuous motor imagery decoding performance in development cross-validation. However, this relationship attenuated substantially when evaluated on a strictly held-out, locked cohort of unseen subjects, with confidence intervals spanning zero.
* **Key Scientific Takeaway:** The findings support continued scientific investigation of resting-state neurophysiology for pre-task subject characterization, while demonstrating that brief resting recordings do not currently support robust individual-level aptitude prediction or the replacement of task-specific BCI calibration.
* **Methodological Recommendation:** Future studies investigating electrophysiological predictors of BCI performance must adopt continuous performance outcomes, transparent reporting of measurement reliability, and strict hold-out evaluation protocols to prevent overestimating real-world generalization.

---

## 15. Archival and Internal Rhetoric Decommissioning

> [!CAUTION]
> **INTERNAL ONLY / NOT FOR MANUSCRIPT**  
> The following concepts, terms, and sections from early project planning and intermediate notes are permanently decommissioned from the manuscript narrative:
> * *Grand Strategic Pitch*
> * *Four Publication Pillars*
> * *Translational Application / Deployment Pipeline*
> * *Strategic Pitch / Commercial Positioning*
> * *Highest Exploratory Point Estimate Rhetoric*
> * *Investor / Startup / Pitch Language*
>
> All manuscript drafts must maintain an objective, dispassionate scientific tone adhering to IEEE Transactions on Neural Systems and Rehabilitation Engineering (TNSRE) standards.

---
