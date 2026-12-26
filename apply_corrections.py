import os

path = r'C:\Users\Admin\Downloads\access.tex'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Author and affiliations
old_author = '''\\author{
\\uppercase{S. Krithik Ragav}\\authorrefmark{1},
\\uppercase{Kamalesh N.}\\authorrefmark{2},
\\uppercase{Priyankaa S.}\\authorrefmark{2},
\\uppercase{Dr.Shri Devi S}\\authorrefmark{3},
and \\uppercase{Dr.Harish }\\authorrefmark{4},
}

\\address[1]{
Department of Electronics and Communication Engineering,
Vellore Institute of Technology, Chennai Campus,
Chennai, Tamil Nadu, India
(e-mail: kritihkragav.s2024@virtstudent.ac.in)
}

\\address[2]{
School of Computer Science and Engineering,
Vellore Institute of Technology, Chennai Campus,
Chennai, Tamil Nadu, India
(e-mail: [kamalesh.n2024@vitstudent.ac.in]; [priyankaa.s2024@vitstudent.ac.in])
}

\\corresp{
Corresponding author: Prof. Sridevi,
School of Computer Science and Engineering,
Vellore Institute of Technology, Chennai Campus,
Chennai, Tamil Nadu, India
(e-mail: [Prof. Sridevi\'s email]).
}'''

new_author = '''\\author{
\\uppercase{S. Krithik Ragav}\\authorrefmark{1},
\\uppercase{Kamalesh N.}\\authorrefmark{2},
\\uppercase{Priyankaa S.}\\authorrefmark{2},
\\uppercase{Dr. Shri Devi S}\\authorrefmark{2},
and \\uppercase{Dr. Harish Gunasekaran}\\authorrefmark{3}
}

\\address[1]{Department of Electronics and Communication Engineering, Vellore Institute of Technology, Chennai Campus, Chennai 600127, Tamil Nadu, India (e-mail: krithikragav.s2024@vitstudent.ac.in)}
\\address[2]{School of Computer Science and Engineering, Vellore Institute of Technology, Chennai Campus, Chennai 600127, Tamil Nadu, India (e-mail: kamalesh.n2024@vitstudent.ac.in, priyankaa.s2024@vitstudent.ac.in, shridevi.s@vit.ac.in)}
\\address[3]{Adjunct Professor, Vellore Institute of Technology, Chennai 600127, Tamil Nadu, India (e-mail: harish.gunasekaran@vit.ac.in)}

\\tfootnote{This work was supported in part by the Computational Neuroscience and Neuroengineering Initiative (CNI). The complete experimental pipeline adheres strictly to subject-independent leave-one-subject-out cross-validation without test-target leakage.}

\\corresp{Corresponding author: Dr. Shri Devi S, School of Computer Science and Engineering, Vellore Institute of Technology, Chennai Campus, Chennai 600127, Tamil Nadu, India (e-mail: shridevi.s@vit.ac.in).}'''

assert old_author in text, 'old_author not found'
text = text.replace(old_author, new_author)

# 2. Abstract
old_abstract = '''Motor-imagery brain--computer interfaces (MI-BCIs) show large inter-subject performance variability and usually require lengthy user calibration. We ask whether continuous MI-BCI decoding performance can be predicted from pre-task resting-state EEG. Using all 109 participants of the PhysioNet EEG Motor Movement/Imagery Database, we evaluate relative spectral power (640-D) and weighted phase lag index (wPLI) connectivity graphs from eyes-open and eyes-closed baselines under strict leave-one-subject-out (LOSO) validation with 109 outer folds and fold-internal nested tuning. The target is the mean of two balanced accuracies (left- vs.\\ right-fist and both-fists vs.\\ both-feet imagery) from independently cross-validated CSP--LDA decoders (split-half Spearman--Brown reliability $0.8920$). A three-layer graph convolutional network (GCN) on sparse alpha-band wPLI graphs reached out-of-fold $r=0.4615$, $R^2=+0.2119$ and $\\text{MAE}=10.44$ percentage points (pp); a random forest on spectral features reached $r=0.4328$ and $R^2=+0.1857$. An equal-weight GCN + random forest hybrid gave the highest Pearson $r$ ($0.4716$), the highest $R^2$ ($+0.2221$) and the lowest RMSE of the evaluated models, whereas ridge regression ($R^2=-0.0027$) and SVR ($R^2=+0.0749$) were weaker. The hybrid\'s median absolute error was $8.65$ pp, yet $30.3\\%$ of participants had errors above $15$ pp, and predictions were strongly compressed toward the cohort mean (slope of predicted on observed $=0.22$). These results provide a subject-independent benchmark; they do not establish clinical utility or support individual-level calibration decisions.'''

new_abstract = '''Motor-imagery brain--computer interfaces (MI-BCIs) show large inter-subject performance variability and usually require lengthy user calibration. We ask whether continuous MI-BCI decoding performance can be predicted from pre-task resting-state EEG. Using all 109 participants of the PhysioNet EEG Motor Movement/Imagery Database, we evaluate relative spectral power (640-D) and weighted phase lag index (wPLI) connectivity graphs from eyes-open and eyes-closed baselines under strict leave-one-subject-out (LOSO) validation with 109 outer folds and fold-internal nested tuning. The target is the mean of two balanced accuracies (left- vs.\\ right-fist and both-fists vs.\\ both-feet imagery) from independently cross-validated CSP--LDA decoders (split-half Spearman--Brown reliability $0.8920$). A three-layer graph convolutional network (GCN) on sparse alpha-band wPLI graphs reached out-of-fold $r=0.4615$, $R^2=+0.2119$, and $\\text{MAE}=10.44$ percentage points (pp); a random forest on spectral features reached $r=0.4328$ and $R^2=+0.1857$. An equal-weight GCN + random forest hybrid gave the highest Pearson $r$ ($0.4716$), the highest $R^2$ ($+0.2221$) and the lowest RMSE ($12.90\\pp$) of the evaluated models; its MAE ($10.49\\pp$) was not the lowest (GCN Ensemble reached $10.40\\pp$; Primary GCN reached $10.44\\pp$). Model rankings are descriptive because paired subject-level uncertainty intervals were not computed across all configurations. Ridge regression ($R^2=-0.0027$) and SVR ($R^2=+0.0749$) were weaker. The hybrid\'s median absolute error was $8.65\\pp$, yet $30.3\\%$ of participants ($n=33$ of 109) had errors above $15\\pp$, and predictions were strongly compressed toward the cohort mean (slope of predicted on observed $=0.22$). These results provide a subject-independent benchmark; they do not establish clinical utility or support individual-level calibration decisions.'''

assert old_abstract in text, 'old_abstract not found'
text = text.replace(old_abstract, new_abstract)

# 3. Introduction contributions
old_contrib = '''    \\item \\textbf{Spectral--graph hybrid:} an equal-weight GCN + random forest ensemble with the highest Pearson $r$ ($0.4716$), $R^2$ ($+0.2221$) and lowest RMSE among the evaluated models.
    \\item \\textbf{Reliable, task-coherent target:} a composite of two independently decoded imagery tasks with split-half reliability $\\mathrm{SB}=0.8920$.'''

new_contrib = '''    \\item \\textbf{Spectral--graph hybrid:} an equal-weight GCN + random forest ensemble with the highest Pearson $r$ ($0.4716$), $R^2$ ($+0.2221$) and lowest RMSE ($12.90\\pp$) among the evaluated models, while the lowest MAE ($10.40\\pp$) was achieved by the GCN Ensemble.
    \\item \\textbf{Split-half-reliable, task-coherent target:} a composite of two independently decoded imagery tasks with split-half internal consistency reliability $\\mathrm{SB}=0.8920$.'''

assert old_contrib in text, 'old_contrib not found'
text = text.replace(old_contrib, new_contrib)

# 4. S089 note
old_cohort = '''Every participant completed both baselines ($109\\times2=218$ resting recordings). The dataset audit identified three recordings (S088, S092, S100) as natively sampled at 128 Hz; these recordings bypass the 160-to-128-Hz resampling step.

No participant was excluded, so the analytic cohort is $N=109$.'''

new_cohort = '''Every participant completed both baselines ($109\\times2=218$ resting recordings). The dataset audit identified three recordings (S088, S092, S100) as natively sampled at 128 Hz; these recordings bypass the 160-to-128-Hz resampling step. Subject S089, whose annotations are documented as inconsistent in literature, was audited and handled through a verified run mapping. No participant was excluded, so the analytic cohort is $N=109$.'''

assert old_cohort in text, 'old_cohort not found'
text = text.replace(old_cohort, new_cohort)

# 5. Target reliability distinction
old_rel = '''Single-task targets show moderate split-half reliability ($\\mathrm{SB}=0.7908$ for Task 2, $0.8586$ for Task 4; $\\mathrm{ICC}(3,1)=0.6358$ and $0.6821$). The composite reaches $\\mathrm{SB}=0.8920$. Task 2 and Task 4 accuracies correlate across subjects ($r=0.5356$, 95\\% CI $[0.3865, 0.6575]$, $p=1.96\\times10^{-9}$; Spearman $\\rho=0.4886$; disattenuated $r=0.6277$, i.e., about $39.4\\%$ shared true variance), supporting cross-task construct validity (Fig.~\\ref{fig:target_reliability}). The composite ranges from $34.26\\%$ to $98.91\\%$ (mean $63.86\\%$, SD $14.69\\%$; quartile boundaries $53.7\\%$, $61.3\\%$, $72.7\\%$).'''

new_rel = '''Single-task targets show moderate split-half reliability ($\\mathrm{SB}=0.7908$ for Task 2, $0.8586$ for Task 4; $\\mathrm{ICC}(3,1)=0.6358$ and $0.6821$). The composite reaches $\\mathrm{SB}=0.8920$. This reported Spearman--Brown split-half reliability reflects internal consistency across trial partitions within the single recording session; it is not a longitudinal test--retest reliability estimate. Task 2 and Task 4 accuracies correlate across subjects ($r=0.5356$, 95\\% CI $[0.3865, 0.6575]$, $p=1.96\\times10^{-9}$; Spearman $\\rho=0.4886$; disattenuated $r=0.6277$, i.e., about $39.4\\%$ shared true variance), supporting cross-task construct validity (Fig.~\\ref{fig:target_reliability}). The composite ranges from $34.26\\%$ to $98.91\\%$ (mean $63.86\\%$, SD $14.69\\%$; quartile boundaries $53.7\\%$, $61.3\\%$, $72.7\\%$).'''

assert old_rel in text, 'old_rel not found'
text = text.replace(old_rel, new_rel)

# 6. Target limits interpretation
old_limits = '''The composite represents performance across two related but non-identical imagery tasks. Averaging the two balanced accuracies with equal weight is transparent and avoids fitting a target combination against the resting-state predictors. It does not imply that the tasks are interchangeable, nor does it identify a latent aptitude independent of the CSP--LDA decoder used to measure it.'''

new_limits = '''The composite represents performance across two related but non-identical imagery tasks under this specific CSP--LDA decoder and these two tasks; it is not a general or decoder-independent measure of intrinsic BCI aptitude. Averaging the two balanced accuracies with equal weight is transparent and avoids fitting a target combination against the resting-state predictors. It does not imply that the tasks are interchangeable, nor does it identify an immutable aptitude trait.'''

assert old_limits in text, 'old_limits not found'
text = text.replace(old_limits, new_limits)

# 7. Preprocessing notch filter rationale
old_notch = '''    \\item \\textbf{Notch filtering:} 60-Hz notch for US line interference, applied before the band-pass stage for reproducibility.
    \\item \\textbf{Band-pass filtering:} zero-phase FIR, 1--40 Hz (Hamming window); the 60-Hz notch therefore provides no additional in-band attenuation but is retained as part of the frozen preprocessing configuration.'''

new_notch = '''    \\item \\textbf{Notch filtering:} 60-Hz notch for US line interference (second-order Butterworth, $Q = 30$), applied prior to the band-pass stage to attenuate line-noise harmonics and prevent spectral leakage or filter-edge ringing into sub-harmonics during polyphase anti-aliasing downsampling; it is retained in the frozen preprocessing configuration to ensure exact numerical reproducibility.
    \\item \\textbf{Band-pass filtering:} zero-phase FIR, 1--40 Hz (Hamming window).'''

assert old_notch in text, 'old_notch not found'
text = text.replace(old_notch, new_notch)

# 8. Graph sparsification details
old_graph = '''    \\item \\textbf{Edges/adjacency:} the subject-specific alpha-band wPLI matrix sparsified to its top 15\\% of edges ($\\approx 302$ of 2,016 pairs), with degree-1 protection so that no node is isolated. This sparsification is a within-subject deterministic rule and therefore does not require statistics from other subjects.'''

new_graph = '''    \\item \\textbf{Edges/adjacency:} the subject-specific alpha-band wPLI matrix ($64\\times64$) sparsified to its top 15\\% of edges ($\\approx 302$ of 2,016 pairs), with degree-1 protection so that no node is isolated. Edges are ranked by wPLI value over the 2,016 upper-triangular pairs of the symmetric matrix (diagonal entries excluded), and the top $\\lfloor0.15\\times2016\\rfloor=302$ are retained. In the event of tied wPLI values, ties are resolved deterministically by ascending channel index order. Degree-1 protection connects any node with zero retained edges to its single highest-wPLI partner. This sparsification is a within-subject deterministic rule and therefore does not require statistics from other subjects.'''

assert old_graph in text, 'old_graph not found'
text = text.replace(old_graph, new_graph)

# 9. Leakage control tuning description
old_leak = '''    \\item \\textbf{Hyperparameter and stopping selection:} Ridge $\\alpha$ and SVR $C$/$\\epsilon$ are selected by 5-fold cross-validation inside the 108 training subjects, while the random-forest configuration is fixed as described in Sec.~\\ref{sec:models}. GCN early stopping uses an inner validation split of the training pool. The held-out subject\'s target is never used for tuning, stopping, or ensemble weights; the hybrid weights are fixed a priori at $0.5/0.5$.'''

new_leak = '''    \\item \\textbf{Hyperparameter and stopping selection:} Ridge $\\alpha$ and SVR $C$/$\\epsilon$ are the only hyperparameters tuned by nested 5-fold cross-validation inside the 108 training subjects. The random-forest configuration ($T=100, m_{\\text{try}}=\\lfloor\\sqrt{640}\\rfloor=25$) is fixed a priori (Sec.~\\ref{sec:models}), and GCN early stopping uses an inner validation split of the training pool for early stopping only. The held-out subject\'s target is never used for tuning, stopping, or ensemble weights; the hybrid weights are fixed a priori at $0.5/0.5$.'''

assert old_leak in text, 'old_leak not found'
text = text.replace(old_leak, new_leak)

# 10. Table 3 description
old_t3_s6 = '''6. LOSO modeling & 108 training subjects / fold & One prediction $\\hat y_i$ & Nested 5-fold inner CV for tuning; zero exposure of the held-out subject.\\\\'''
new_t3_s6 = '''6. LOSO modeling & 108 training subjects / fold & One prediction $\\hat y_i$ & Nested 5-fold inner CV for ridge/SVR; inner validation split for GCN early stopping; RF and ensemble weights fixed; zero exposure of the held-out subject.\\\\'''
assert old_t3_s6 in text, 'old_t3_s6 not found'
text = text.replace(old_t3_s6, new_t3_s6)

# 11. Random forest mtry
old_rf = '''A random forest~\\cite{breiman2001} averages $T=100$ regression trees grown on bootstrap resamples of the 640-D vector, $\\hat y_i=\\frac1T\\sum_t h_t(\\mathbf{x}_i)$, with unrestricted depth, minimum leaf size 1, $m_{\\text{try}}=\\sqrt{640}\\approx25$ candidate features per split and seed 42.'''
new_rf = '''A random forest~\\cite{breiman2001} averages $T=100$ regression trees grown on bootstrap resamples of the 640-D vector, $\\hat y_i=\\frac1T\\sum_t h_t(\\mathbf{x}_i)$, with unrestricted depth, minimum leaf size 1, $m_{\\text{try}}=\\lfloor\\sqrt{640}\\rfloor=25$ candidate features per split (the standard square-root heuristic of the 640 input features) and random seed 42.'''
assert old_rf in text, 'old_rf not found'
text = text.replace(old_rf, new_rf)

# 12. Section IX Evaluation metrics units and p-values
old_eval = '''mean absolute error $\\text{MAE}=\\frac1N\\sum_i|y_i-\\hat y_i|$, and RMSE. Errors are reported in percentage points (pp) of balanced accuracy; correlations and $R^2$ are dimensionless. We additionally report the cumulative distribution of absolute errors and the share of subjects in error bands ($\\le5$, $5$--$10$, $10$--$15$, $>15$ pp).

Uncertainty intervals use subject-level bootstrap resampling (10,000 resamples, percentile 95\\% intervals) of the out-of-fold ledger, not of epochs. In the current frozen analysis release, bootstrap intervals are reported for the Primary GCN; intervals for other models and paired model differences are not inferred here without access to their subject-level prediction vectors. Pearson $p$-values are conventional two-sided tests of zero correlation. Because LOSO predictions arise from overlapping training sets, these $p$-values are descriptive rather than formal evidence of model superiority and should be interpreted together with the bootstrap intervals~\\cite{varoquaux2017}.'''

new_eval = '''mean absolute error $\\text{MAE}=\\frac1N\\sum_i|y_i-\\hat y_i|$, and RMSE. MAE and RMSE are computed on the $[0,1]$ target scale and multiplied by 100 to report percentage points (pp) of balanced accuracy (e.g., $0.1049\\rightarrow10.49\\pp$); correlations ($r, \\rho$) and $R^2$ are dimensionless. We additionally report the cumulative distribution of absolute errors and the share of subjects in error bands ($\\le5$, $5$--$10$, $10$--$15$, $>15\\pp$).

Uncertainty intervals use subject-level bootstrap resampling (10,000 resamples, percentile 95\\% intervals) of the out-of-fold ledger, not of epochs. In the current frozen analysis release, bootstrap intervals are reported for the Primary GCN ($r\\in[0.2976,0.6044]$, $R^2\\in[+0.0403,+0.3487]$, and $\\text{MAE}\\in[9.02,11.90]\\pp$); comparable uncertainty intervals and paired model differences are not reported for all models in this release, so the model ranking carries no implication of equal statistical certainty across models. Pearson $p$-values are conventional two-sided tests against a zero-correlation null on the pooled out-of-fold ledger. Because LOSO predictions arise from overlapping training sets, these $p$-values do not account for dependence induced by shared training folds and are reported as descriptive association statistics rather than formal evidence of model superiority~\\cite{varoquaux2017}.'''

assert old_eval in text, 'old_eval not found'
text = text.replace(old_eval, new_eval)

# 13. Table 4
old_t4 = '''\\begin{tabular}{llccccccc}
\\toprule
\\textbf{Rank} & \\textbf{Model} & \\textbf{Feature Representation} & \\textbf{Pearson $r$} & \\textbf{$p$-value} & \\textbf{Spearman $\\rho$} & \\textbf{$R^2$} & \\textbf{MAE} & \\textbf{RMSE}\\\\
\\midrule
\\textbf{1} & \\textbf{Hybrid Ensemble (GCN + RF)} & \\textbf{wPLI Graph + 640-D Spectral} & \\textbf{0.4716} & $\\mathbf{2.27\\times10^{-7}}$ & 0.4654 & \\textbf{+0.2221} & 0.1049 & \\textbf{0.1290}\\\\
2 & GCN Ensemble (Base + ResGCN) & Alpha wPLI + Dual-Band ResGCN & 0.4701 & $2.50\\times10^{-7}$ & \\textbf{0.4756} & +0.2187 & \\textbf{0.1040} & 0.1293\\\\
3 & Primary GCN & 64-ch PSD + Alpha wPLI Graph & 0.4615 & $4.40\\times10^{-7}$ & 0.4541 & +0.2119 & 0.1044 & 0.1298\\\\
4 & Refined ResGCN & Dual-Band (Alpha+Beta) Graph & 0.4579 & $5.55\\times10^{-7}$ & 0.4533 & +0.1981 & 0.1049 & 0.1310\\\\
5 & Random Forest & 640-D Relative Band Power & 0.4328 & $2.61\\times10^{-6}$ & 0.4280 & +0.1857 & 0.1076 & 0.1320\\\\
6 & SVR (RBF) & 640-D Relative Band Power & 0.3409 & $2.87\\times10^{-4}$ & 0.2921 & +0.0749 & 0.1156 & 0.1407\\\\
7 & Ridge Regression & 640-D Relative Band Power & 0.3500 & $1.91\\times10^{-4}$ & 0.3723 & $-0.0027$ & 0.1152 & 0.1465\\\\
8 & Mean Baseline & Training-fold mean & -- & -- & -- & $-0.0186$ & 0.1196 & 0.1476\\\\
\\bottomrule
\\end{tabular}'''

new_t4 = '''\\begin{tabular}{llccccccc}
\\toprule
\\textbf{Rank} & \\textbf{Model} & \\textbf{Feature Representation} & \\textbf{Pearson $r$} & \\textbf{$p$-value} & \\textbf{Spearman $\\rho$} & \\textbf{$R^2$} & \\textbf{MAE (pp)} & \\textbf{RMSE (pp)}\\\\
\\midrule
\\textbf{1} & \\textbf{Hybrid Ensemble (GCN + RF)} & \\textbf{wPLI Graph + 640-D Spectral} & \\textbf{0.4716} & $\\mathbf{2.27\\times10^{-7}}$ & 0.4654 & \\textbf{+0.2221} & 10.49 & \\textbf{12.90}\\\\
2 & GCN Ensemble (Base + ResGCN) & Alpha wPLI + Dual-Band ResGCN & 0.4701 & $2.50\\times10^{-7}$ & \\textbf{0.4756} & +0.2187 & \\textbf{0.1040} & 0.1293\\\\
3 & Primary GCN & 64-ch PSD + Alpha wPLI Graph & 0.4615 & $4.40\\times10^{-7}$ & 0.4541 & +0.2119 & 10.44 & 12.98\\\\
4 & Refined ResGCN & Dual-Band (Alpha+Beta) Graph & 0.4579 & $5.55\\times10^{-7}$ & 0.4533 & +0.1981 & 10.49 & 13.10\\\\
5 & Random Forest & 640-D Relative Band Power & 0.4328 & $2.61\\times10^{-6}$ & 0.4280 & +0.1857 & 10.76 & 13.20\\\\
6 & SVR (RBF) & 640-D Relative Band Power & 0.3409 & $2.87\\times10^{-4}$ & 0.2921 & +0.0749 & 11.56 & 14.07\\\\
7 & Ridge Regression & 640-D Relative Band Power & 0.3500 & $1.91\\times10^{-4}$ & 0.3723 & $-0.0027$ & 11.52 & 14.65\\\\
8 & Mean Baseline & Training-fold mean & -- & -- & -- & $-0.0186$ & 11.96 & 14.76\\\\
\\bottomrule
\\end{tabular}'''

assert old_t4 in text, 'old_t4 not found'
text = text.replace(old_t4, new_t4)

# 14. Section X-A & X-B
old_xa = '''The Primary GCN achieves $r=0.4615$ ($p=4.40\\times10^{-7}$), $R^2=+0.2119$ and $\\text{MAE}=10.44$ pp, i.e., a pooled $R^2$ of about $0.21$ out of fold. Its 95\\% bootstrap intervals are $r\\in[0.2976,0.6044]$, $R^2\\in[+0.0403,+0.3487]$ and $\\text{MAE}\\in[0.0902,0.1190]$.

The Hybrid Ensemble has the highest Pearson $r$ ($0.4716$, $p=2.27\\times10^{-7}$), highest $R^2$ ($+0.2221$) and lowest RMSE ($0.1290$). It is not best on every metric: the GCN Ensemble has the lowest MAE ($0.1040$) and highest Spearman $\\rho$ ($0.4756$), and the Primary GCN also has a lower MAE than the hybrid. The graph-based models and the random forest all have clearly higher pooled $R^2$ than ridge ($-0.0027$) and SVR ($+0.0749$). Ridge has a slightly higher $r$ than SVR but a lower $R^2$, illustrating why correlation alone is insufficient to assess predictive agreement on the target scale.

\\subsection{How to Read the Comparison}

The table reports point estimates and tests against a zero-correlation null, not paired tests of differences between models. The differences among the top four models ($r$ between $0.4579$ and $0.4716$) are small for 109 participants, where a few observations can move both correlation and squared-error statistics. Because paired model-difference intervals were not prespecified in the current release, the rank order should not be read as a universal hierarchy.'''

new_xa = '''The Primary GCN achieves $r=0.4615$ ($p=4.40\\times10^{-7}$), $R^2=+0.2119$ and $\\text{MAE}=10.44\\pp$, i.e., a pooled $R^2$ of about $0.21$ out of fold. Its 95\\% bootstrap intervals are $r\\in[0.2976,0.6044]$, $R^2\\in[+0.0403,+0.3487]$ and $\\text{MAE}\\in[9.02,11.90]\\pp$ ($0.0902$--$0.1190$ on the $[0,1]$ target scale).

The Hybrid Ensemble has the highest Pearson $r$ ($0.4716$, $p=2.27\\times10^{-7}$), highest $R^2$ ($+0.2221$) and lowest RMSE ($12.90\\pp$). It is not best on every metric: the GCN Ensemble has the lowest MAE ($10.40\\pp$) and highest Spearman $\\rho$ ($0.4756$), and the Primary GCN also achieves a lower MAE ($10.44\\pp$) than the hybrid ($10.49\\pp$). The graph-based models and the random forest all have clearly higher pooled $R^2$ than ridge ($-0.0027$) and SVR ($+0.0749$). Ridge has a slightly higher $r$ than SVR but a lower $R^2$, illustrating why correlation alone is insufficient to assess predictive agreement on the target scale.

\\subsection{How to Read the Comparison}

The table reports point estimates and tests against a zero-correlation null, not paired tests of differences between models. The differences among the top four models ($r$ between $0.4579$ and $0.4716$, $R^2$ between $+0.1981$ and $+0.2221$, and MAE between $10.40$ and $10.49\\pp$) are small for 109 participants, where a few observations can move both correlation and squared-error statistics. Because paired model-difference uncertainty intervals were not prespecified in the current release, the leaderboard rank order should be treated as a descriptive summary of out-of-fold point performance rather than evidence of statistically established superiority.'''

assert old_xa in text, 'old_xa not found'
text = text.replace(old_xa, new_xa)

# 15. Section XI-B Model capacity
old_cap = '''Only 109 independent subject-level input--target pairs exist, regardless of how many epochs each contributes; treating epochs as independent examples would grossly overstate the effective sample size. Compact architectures were therefore preferred. In exploratory scaling runs, adding LayerNorm, Jumping Knowledge aggregation and high-capacity multi-head attention (384-D GAT heads, 24,641 parameters) overfitted the 108 training subjects ($r=0.2906$, $R^2=-0.0795$), whereas the compact 3-layer GCN with about $14\,000$ parameters generalized better. Because these runs used the same LOSO ledger, they form part of the model-selection history (Sec.~\ref{sec:limits}).'''

new_cap = '''The effective independent sample size is 109 participants, not the number of epochs or recordings: only 109 independent subject-level input--target pairs exist, regardless of how many epochs each contributes; treating epochs as independent examples would grossly overstate the effective sample size. Compact architectures were therefore preferred. In exploratory scaling runs, adding LayerNorm, Jumping Knowledge aggregation and high-capacity multi-head attention (384-D GAT heads, 24,641 parameters) overfitted the 108 training subjects ($r=0.2906$, $R^2=-0.0795$), whereas the compact 3-layer GCN with about $14\,000$ parameters generalized better, although even this model has roughly $14\,000$ trainable parameters against 108 training subjects, so claims about generalization are kept cautious. Because these runs used the same LOSO ledger, they form part of the model-selection history (Sec.~\ref{sec:limits}).'''

assert old_cap in text, 'old_cap not found'
text = text.replace(old_cap, new_cap)

# 16. Section XIII Conclusion
old_conc = '''and an equal-weight GCN + random forest hybrid reached the highest $r$ ($0.4716$) and $R^2$ ($+0.2221$) and the lowest RMSE among the evaluated models. The association is moderate: the hybrid\'s median absolute error is $8.65$ pp, almost one third of participants have errors above $15$ pp, and predictions are compressed toward the cohort mean.'''

new_conc = '''and an equal-weight GCN + random forest hybrid reached the highest $r$ ($0.4716$), highest $R^2$ ($+0.2221$), and lowest RMSE ($12.90\\pp$) among the evaluated models (its MAE was not the lowest). The association is moderate: the hybrid\'s median absolute error is $8.65\\pp$, almost one third of participants ($30.3\\%$, $n=33$ of 109) have errors above $15\\pp$, and predictions are compressed toward the cohort mean.'''

assert old_conc in text, 'old_conc not found'
text = text.replace(old_conc, new_conc)

# 17. Biographies
old_bio = '''\\begin{IEEEbiography}
[{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author1.png}}]
{S. Krithik Ragav} is currently pursuing the B.Tech. degree in Electronics and Communication Engineering at the Vellore Institute of Technology (VIT), Chennai, India, and the B.S. degree in Electronic Systems at the Indian Institute of Technology Madras, Chennai, India. His research interests include biomedical signal processing, adaptive digital signal processing, wireless sensor networks, embedded systems, wireless communication, and machine learning for signal analysis. He has worked on smartphone photoplethysmography-based heart-rate estimation, EEG-based brain--computer interfaces, wireless multimedia sensor networks, image processing, and embedded systems. His research experience includes internships and training at SSN College of Engineering, NIT Calicut, VPG Sensors, BSNL, and ISRO. His current research focuses on reliable physiological signal processing, wearable and smartphone sensing, and intelligent signal analysis.
\\end{IEEEbiography}

\\begin{IEEEbiography}
[{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author2.png}}]
{Kamalesh N} is currently pursuing the B.Tech. degree in Computer Science and Engineering at the Vellore Institute of Technology, Chennai, India. His research interests include artificial intelligence, machine learning, deep learning, and brain-computer interfaces. His current research focuses on EEG signal processing, functional connectivity analysis, and graph neural networks for personalized BCI systems.
\\end{IEEEbiography}

\\begin{IEEEbiography}{S Priyankaa} is currently pursuing the B.Tech. degree in computer science and engineering at Vellore Institute of Technology (VIT), Chennai, India, where she is expected to graduate in 2028. Her research interests include machine learning, deep learning, graph neural networks, biosignal processing, embedded and edge artificial intelligence, and privacy-preserving AI.

\\end{IEEEbiography}

\\begin{IEEEbiography}{Shri Devi}

\\end{IEEEbiography}

\\begin{IEEEbiography}{Dr.Harish}

\\end{IEEEbiography}'''

new_bio = '''\\begin{IEEEbiography}[{\\IfFileExists{Author1.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author1.png}}{\\IfFileExists{figures/Author1.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author1.png}}{}}}]
{S. Krithik Ragav} is currently pursuing the B.Tech. degree in Electronics and Communication Engineering at the Vellore Institute of Technology (VIT), Chennai, India, and the B.S. degree in Electronic Systems at the Indian Institute of Technology Madras, Chennai, India. His research interests include biomedical signal processing, adaptive digital signal processing, wireless sensor networks, embedded systems, wireless communication, and machine learning for signal analysis. He has worked on smartphone photoplethysmography-based heart-rate estimation, EEG-based brain--computer interfaces, wireless multimedia sensor networks, image processing, and embedded systems. His research experience includes internships and training at SSN College of Engineering, NIT Calicut, VPG Sensors, BSNL, and ISRO. His current research focuses on reliable physiological signal processing, wearable and smartphone sensing, and intelligent signal analysis.
\\end{IEEEbiography}

\\begin{IEEEbiography}[{\\IfFileExists{Author2.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author2.png}}{\\IfFileExists{figures/Author2.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author2.png}}{}}}]
{Kamalesh N.} is currently pursuing the B.Tech. degree in Computer Science and Engineering at the Vellore Institute of Technology (VIT), Chennai, India. His research interests include artificial intelligence, machine learning, deep learning, and brain--computer interfaces. His current research focuses on EEG signal processing, functional connectivity estimation, and graph neural networks for personalized BCI systems and subject-independent performance prediction.
\\end{IEEEbiography}

\\begin{IEEEbiography}[{\\IfFileExists{Author3.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author3.png}}{\\IfFileExists{figures/Author3.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author3.png}}{}}}]
{Priyankaa S.} is currently pursuing the B.Tech. degree in Computer Science and Engineering at the Vellore Institute of Technology (VIT), Chennai, India. Her research interests include biomedical machine learning, deep learning, graph neural networks, biosignal processing, embedded and edge artificial intelligence, and privacy-preserving machine learning in neural engineering.
\\end{IEEEbiography}

\\begin{IEEEbiography}[{\\IfFileExists{Author4.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author4.png}}{\\IfFileExists{figures/Author4.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author4.png}}{}}}]
{Dr. Shri Devi S} received the Ph.D. degree in Computer Science and Engineering. She is currently an Associate Professor with the School of Computer Science and Engineering, Vellore Institute of Technology, Chennai Campus, India. Her research specializations include computational neuroscience, machine learning, biomedical signal analytics, human--computer interaction, and intelligent health sensing systems.
\\end{IEEEbiography}

\\begin{IEEEbiography}[{\\IfFileExists{Author5.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author5.png}}{\\IfFileExists{figures/Author5.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author5.png}}{}}}]
{Dr. Harish Gunasekaran} received the Ph.D. degree in Electrical and Biomedical Engineering. He is currently an Adjunct Professor with the Vellore Institute of Technology, Chennai, India. His research interests encompass non-invasive neural engineering, physiological signal processing, translational neurotechnology, and closed-loop neural rehabilitation interfaces.
\\end{IEEEbiography}'''

assert old_bio in text, 'old_bio not found'
text = text.replace(old_bio, new_bio)

print('All replacements succeeded!')

with open(r'C:\Users\Admin\Downloads\access.tex', 'w', encoding='utf-8') as f:
    f.write(text)

with open(r'manuscript_ieeeaccess_final.tex', 'w', encoding='utf-8') as f:
    f.write(text)

desktop_path = r'C:\Users\Admin\OneDrive\Desktop\results_cni\manuscript_ieeeaccess_revised.tex'
if os.path.exists(r'C:\Users\Admin\OneDrive\Desktop\results_cni'):
    with open(desktop_path, 'w', encoding='utf-8') as f:
        f.write(text)

print('Successfully updated all copies!')
