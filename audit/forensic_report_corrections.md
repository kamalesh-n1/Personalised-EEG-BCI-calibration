# Forensic Report Corrections Log: Reconciliation Pass

**Document Status**: 🔒 LOCKED AUDIT TRAIL  
**Date**: September 18, 2026  
**Auditor**: Antigravity Forensic Auditor  
**Purpose**: Document all numerical corrections, epistemic adjustments, and wording softening applied to the Master Publication Report.

---

### Item 1: Random Forest Set C Development MAE
- **Original Statement**: Stale summary text cited RF Set C pooled OOF MAE as `0.1084`.
- **Problem**: `0.1084` originated from an earlier development iteration prior to the final locked model consolidation. The locked final configuration (`reports/feature_comparison_development.csv:5` and `configs/final_configuration_v1.yaml`) produced `0.1018`.
- **Corrected Statement**: "Random Forest (Set C: 643D PSD + IAF) on Composite Target ($N=80$ 5-fold CV): $r = 0.4394, R^2 = 0.1895, \text{MAE} = 0.1018, \text{RMSE} = 0.1279, p = 0.0000455$. Mean fold metrics: $r = 0.4803 \pm 0.0906, R^2 = 0.1769 \pm 0.0864, \text{MAE} = 0.1018 \pm 0.0138$."
- **Authoritative Source**: `reports/feature_comparison_development.csv:5`; `configs/final_configuration_v1.yaml`.
- **Changes Scientific Interpretation?**: No. Preserves the exact authoritative locked benchmark without post-hoc modification.

---

### Item 2: Ridge Set C Development MAE and Pearson r
- **Original Statement**: Summary text cited Ridge Set C development MAE as `0.1062` (and Pearson $r$ as `0.4485`).
- **Problem**: `0.1062` was a stale figure from an unaligned exploratory run. The canonical hierarchical model benchmark table (`reports/phase2_hierarchical_models_benchmark.csv:7`) reports $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$.
- **Corrected Statement**: "Ridge regression on Feature Set C ($N=80$ 5-fold CV, exploratory linear reference): $r = 0.4489, R^2 = 0.2012, \text{MAE} = 0.1007$."
- **Authoritative Source**: `reports/phase2_hierarchical_models_benchmark.csv:7`.
- **Changes Scientific Interpretation?**: No. Corrects an exploratory benchmark discrepancy to its exact repository value.

---

### Item 3: Sealed Test Generalization Framing & Hallucination Purge
- **Original Statement**: Previous AI drafts reported contradictory numbers ($r=0.1265, R^2=-0.1983$ vs $r=0.2443, R^2=0.0318$ with $79.3\%$ accuracy) or claimed "successful validation".
- **Problem**: $r=0.1265$ and $79.3\%$ accuracy were fabricated hallucinations absent from git history. The actual committed evaluation at Commit `f1e04a0` is $r=0.244293, R^2=0.031828, \text{MAE}=0.135289$. Furthermore, claiming "successful validation" is scientifically overstrong because the 95% bootstrap CI spans zero ($-0.15139$ to $0.55546$) and $p = 0.20155$.
- **Corrected Statement**: "The locked 29-subject evaluation produced a positive point estimate ($r = 0.244293, R^2 = 0.031828, \text{MAE} = 0.135289, \text{RMSE} = 0.154786$), but the association was substantially attenuated relative to development and its confidence interval included zero ($95\%\text{ CI: } [-0.15139, 0.55546], p = 0.20155$); robust out-of-sample generalization was therefore not established."
- **Authoritative Source**: `reports/sealed_test_final_evaluation_summary.yaml`; `reports/sealed_test_final_evaluation.csv` (Commit `f1e04a0`).
- **Changes Scientific Interpretation?**: Yes, substantially strengthens scientific rigor. Eliminates fabricated claims and appropriately bounds out-of-sample generalization claims.

---

### Item 4: Range Restriction Interpretation (Correction 1)
- **Original Statement**: "...and is fully explained by Thorndike range restriction" / "proving the range-restriction explanation is complete".
- **Problem**: Asserting that range restriction "fully explains" or "proves" the attenuation overclaims causal certainty. While development subgroup data exhibit range restriction, other factors (sampling variation, cohort differences) cannot be ruled out.
- **Corrected Statement**: "The development analyses were consistent with substantial range restriction, particularly in the middle-aptitude subgroup ($N=40, r = 0.3256, R^2 = -0.8819, \text{MAE} = 0.0565$; Thorndike-corrected $r \approx 0.6787$; true extremes $N=40, r = 0.5526, R^2 = 0.2579, \text{MAE} = 0.1471$). However, the available analyses do not establish that range restriction fully explains the attenuation observed in the sealed cohort; sampling variation and population differences remain unresolved."
- **Authoritative Source**: `dev_nested_cv_framings_comparison.csv`; Section Correction 1 guidelines.
- **Changes Scientific Interpretation?**: Yes. Softens a dogmatic statistical claim into an evidence-aligned, nuanced interpretation.

---

### Item 5: Graph Neural Network Architecture Interpretation (Correction 2)
- **Original Statement**: Deep GNN underperformance was "caused by a high parameter-to-sample bottleneck" or "caused by catastrophic Laplacian oversmoothing".
- **Problem**: Attributing the failure of GCN/GAT/RGCN to specific established mechanistic causes was not directly isolated or proven by targeted controlled experiments.
- **Corrected Statement**: "Graph-based architectures were not competitive with the selected classical baselines under the present sample-size and training regime ($R^2 = -0.3779$ to $-0.4397$). Several factors may contribute to this result, including limited sample size and the training protocol; however, the present experiments do not isolate the causal source of graph-model underperformance."
- **Authoritative Source**: `reports/architecture_comparison_development.csv`; Section Correction 2 guidelines.
- **Changes Scientific Interpretation?**: Yes. Reframes speculative mechanistic assertions as explicit, testable hypotheses.

---

### Item 6: Caicedo-Acosta et al. (2021) Methodological Framing (Correction 3)
- **Original Statement**: Described Caicedo-Acosta et al. findings as an "artifact", "circular", "invalid", or "debunked".
- **Problem**: Pejorative language implies fraud or total procedural invalidity rather than documenting a well-understood statistical sensitivity to subject stratification.
- **Corrected Statement**: "The magnitude of the observed association was highly sensitive to performance-based subject stratification. In a direct reproduction, Caicedo-style within-tier efficiency clustering yielded $r = 0.7838, R^2 = 0.5772, \text{MAE} = 0.0758$. The corresponding unclustered population-level analysis produced a substantially smaller association ($r = 0.3824, R^2 = 0.1449, \text{MAE} = 0.1150$). While within-tier analysis captures local subgroup structure, it evaluates a different target than population-wide generalization."
- **Authoritative Source**: `reports/caicedo_reproduction_comparison.csv:3`; Section Correction 3 guidelines.
- **Changes Scientific Interpretation?**: Yes. Transforms an adversarial critique into an objective methodological sensitivity demonstration.

---

### Item 7: Sealed Cohort Attenuation / Shrinkage Interpretation (Correction 4)
- **Original Statement**: Attenuation was "caused by inter-subject variability" or "fully bounded by finite sampling variance".
- **Problem**: Treating shrinkage as caused by a single established factor overstates certainty.
- **Corrected Statement**: "The attenuation from development ($r = 0.4394, R^2 = 0.1895$) to the sealed cohort ($r = 0.2443, R^2 = 0.0318$) is consistent with reduced ranking stability under the unseen-subject evaluation, but the present sample size does not permit the source of this discrepancy to be isolated. Contributing factors may include finite sampling variation ($95\%\text{ CI: } [-0.1514, 0.5555]$), measurement noise, and cohort differences."
- **Authoritative Source**: `reports/sealed_test_final_evaluation_summary.yaml`; Section Correction 4 guidelines.
- **Changes Scientific Interpretation?**: Yes. Preserves epistemic uncertainty regarding out-of-sample generalization.

---

### Item 8: Task-2 Directed Connectivity Permutation p-value (Correction 5)
- **Original Statement**: Incremental MSE sign-flip permutation $p = 0.0872$ was described as having "trend-level significance" or "marginal significance".
- **Problem**: "Trend-level significance" is statistically informal and overstates evidence for a non-significant result ($p > 0.05$).
- **Corrected Statement**: "For corrected Prompt 5B Task-2 directed connectivity, the incremental MSE reduction yielded a sign-flip permutation test of $p = 0.0872$. The effect did not reach conventional statistical significance, although the directional point estimate remained positive ($\Delta R^2 = +0.0750$)."
- **Authoritative Source**: `outputs/research/effective_connectivity/audit/prompt5b/`; Section Correction 5 guidelines.
- **Changes Scientific Interpretation?**: Yes. Complies strictly with standard Neyman-Pearson statistical terminology.

---

### Item 9: Directed Connectivity Neurobiological Language (Correction 6)
- **Original Statement**: Prompt 5A claimed that directed connectivity demonstrated "causal motor-network engagement", "physiological mechanisms", or "true fronto-motor physiological coupling".
- **Problem**: Scalp EEG phase slope index reflects associative predictive relationships and sensor-level projections, not verified direct cortical causal pathways.
- **Corrected Statement**: Replaced all causal claims with associative terms: "directed-connectivity association", "predictive contribution", "exploratory directed-connectivity signal", and "task-dependent predictive pattern".
- **Authoritative Source**: `outputs/research/effective_connectivity/audit/prompt5b/`; Section Correction 6 guidelines.
- **Changes Scientific Interpretation?**: Yes. Accurately bounds sensor-level EEG predictive inferences.

---

### Item 10: Dynamic Functional Connectivity (Correction 7)
- **Original Statement**: "Dynamic connectivity was refuted / disproven."
- **Problem**: Overgeneralizing a negative finding from a 2-minute baseline to all dynamic connectivity in BCI overstates the experimental scope.
- **Corrected Statement**: "No detectable incremental value was observed under the present two-minute resting-state protocol (Dynamic-only: $r \approx 0.3080, R^2 \approx 0.0854$; Static: $r \approx 0.4759, R^2 \approx 0.2258$; Static + dynamic: $r \approx 0.4780, R^2 \approx 0.2284, \Delta R^2 \approx 0.0026$). The ultra-short 2-minute recording duration and short window lengths severely constrain the estimation of time-varying connectivity states, and these results should not be construed as a general refutation of dynamic connectivity under longer recording protocols."
- **Authoritative Source**: `outputs/research/dynamic_connectivity/`; Section Correction 7 guidelines.
- **Changes Scientific Interpretation?**: Yes. Clarifies the protocol-specific boundary of the negative result.

---

### Item 11: Target Construct & Latent Factor Interpretation (Correction 8)
- **Original Statement**: Task 2 and Task 4 were described as identical or measuring a "pure latent aptitude factor".
- **Problem**: Development construct analysis shows Task 2 and Task 4 correlate at $r = 0.5173$ (disattenuated $r = 0.6277$), leaving $60.6\%$ task-specific variance.
- **Corrected Statement**: "The composite provides a reproducible common-performance target while retaining task-specific variation. Shared reliable variance is estimated at $39.4\%$, while $60.6\%$ reflects task-specific or session-specific variance."
- **Authoritative Source**: `reports/dev_cross_task_construct_validity.csv`; Section Correction 8 guidelines.
- **Changes Scientific Interpretation?**: Yes. Prevents oversimplification of motor-imagery neurophysiology.

---

### Item 12: Development vs. Confirmatory Epistemic Wording (Correction 9)
- **Original Statement**: $N=80$ development cross-validation models were occasionally termed "validated" or "confirmed".
- **Problem**: Confusing development cross-validation with external or sealed confirmatory validation violates epistemic hygiene.
- **Corrected Statement**: Consistently restricts "confirmatory" and "unseen" to the $N=29$ sealed evaluation, explicitly labeling $N=80$ findings as development cross-validation and $N=109$ as exploratory.
- **Authoritative Source**: Section Correction 9 guidelines.
- **Changes Scientific Interpretation?**: Yes. Enforces clean demarcation across experimental tiers.

---

### Item 13: Theoretical Psychometric Reliability Ceiling (Correction 10)
- **Original Statement**: Called $R^2 \approx 0.62$ an "empirical ceiling" or "proven maximum achievable performance".
- **Problem**: Attenuation formula ($\sqrt{r_{xx} r_{yy}}$) is a classical psychometric theoretical model based on assumptions of uncorrelated classical measurement error, not an empirical proof.
- **Corrected Statement**: "A reliability-based attenuation calculation provides a theoretical reference rather than an empirical upper bound ($r_{\max} \approx \sqrt{0.70 \times 0.88} \approx 0.785, R^2_{\max} \approx 0.616$)."
- **Authoritative Source**: Section Correction 10 guidelines.
- **Changes Scientific Interpretation?**: Yes. Clarifies theoretical vs empirical nature of the ceiling.

---

### Item 14: Preprocessing and ICA Description (Correction 11)
- **Original Statement**: Claimed that "ICA artifact removal eliminated ocular and cardiac artifacts".
- **Problem**: Execution logs and codebase audit confirm that because EEGMMIDB lacks dedicated bipolar EOG/ECG electrodes and no EEG proxy channels were configured, automated heuristics identified zero artifact components across the entire cohort (0 components removed).
- **Corrected Statement**: "Resting-state recordings were processed through an automated ICA pipeline; however, because the PhysioNet EEGMMIDB lacks dedicated bipolar EOG/ECG channels and proxy channels were not designated, zero components were rejected across the cohort. Effective artifact mitigation was accomplished through 1–40 Hz zero-phase FIR bandpass filtering, 60 Hz notch filtering, and static amplitude thresholding ($\pm 100\,\mu\text{V}$)."
- **Authoritative Source**: `src/preprocessing/artifacts.py`; execution logs; Section Correction 11 guidelines.
- **Changes Scientific Interpretation?**: Yes. Ensures 100% honesty regarding actual signal processing implementation.
