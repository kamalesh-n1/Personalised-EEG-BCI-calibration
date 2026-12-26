import os

path = r'C:\Users\Admin\Downloads\access.tex'
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
i = 0
n = len(lines)

while i < n:
    line = lines[i]
    
    # 1. Author block (starts around line 36)
    if '\\author{' in line and i < 50:
        # consume until corresp closing }
        author_block = []
        while i < n and not ('\\corresp{' in lines[i]):
            i += 1
        # now inside corresp, find its closing brace
        while i < n and not (lines[i].strip() == '}'):
            i += 1
        i += 1 # skip closing }
        
        new_lines.append('''\\author{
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

\\corresp{Corresponding author: Dr. Shri Devi S, School of Computer Science and Engineering, Vellore Institute of Technology, Chennai Campus, Chennai 600127, Tamil Nadu, India (e-mail: shridevi.s@vit.ac.in).}
''')
        continue

    # 2. Abstract
    if 'Motor-imagery brain--computer interfaces (MI-BCIs) show large inter-subject' in line:
        new_lines.append('''Motor-imagery brain--computer interfaces (MI-BCIs) show large inter-subject performance variability and usually require lengthy user calibration. We ask whether continuous MI-BCI decoding performance can be predicted from pre-task resting-state EEG. Using all 109 participants of the PhysioNet EEG Motor Movement/Imagery Database, we evaluate relative spectral power (640-D) and weighted phase lag index (wPLI) connectivity graphs from eyes-open and eyes-closed baselines under strict leave-one-subject-out (LOSO) validation with 109 outer folds and fold-internal nested tuning. The target is the mean of two balanced accuracies (left- vs.\\ right-fist and both-fists vs.\\ both-feet imagery) from independently cross-validated CSP--LDA decoders (split-half Spearman--Brown reliability $0.8920$). A three-layer graph convolutional network (GCN) on sparse alpha-band wPLI graphs reached out-of-fold $r=0.4615$, $R^2=+0.2119$ and $\\text{MAE}=10.44$ percentage points (pp); a random forest on spectral features reached $r=0.4328$ and $R^2=+0.1857$. An equal-weight GCN + random forest hybrid gave the highest Pearson $r$ ($0.4716$), the highest $R^2$ ($+0.2221$) and the lowest RMSE ($12.90\\pp$) of the evaluated models; its MAE ($10.49\\pp$) was not the lowest (GCN Ensemble reached $10.40\\pp$; Primary GCN reached $10.44\\pp$). Model rankings are descriptive because paired subject-level uncertainty intervals were not computed across all configurations. Ridge regression ($R^2=-0.0027$) and SVR ($R^2=+0.0749$) were weaker. The hybrid\'s median absolute error was $8.65\\pp$, yet $30.3\\%$ of participants ($n=33$ of 109) had errors above $15\\pp$, and predictions were strongly compressed toward the cohort mean (slope of predicted on observed $=0.22$). These results provide a subject-independent benchmark; they do not establish clinical utility or support individual-level calibration decisions.
''')
        i += 1
        continue

    # 3. Intro contributions
    if '\\item \\textbf{Spectral--graph hybrid:}' in line:
        new_lines.append('''    \\item \\textbf{Spectral--graph hybrid:} an equal-weight GCN + random forest ensemble with the highest Pearson $r$ ($0.4716$), $R^2$ ($+0.2221$) and lowest RMSE ($12.90\\pp$) among the evaluated models, while the lowest MAE ($10.40\\pp$) was achieved by the GCN Ensemble.
''')
        i += 1
        continue
    if '\\item \\textbf{Reliable, task-coherent target:}' in line:
        new_lines.append('''    \\item \\textbf{Split-half-reliable, task-coherent target:} a composite of two independently decoded imagery tasks with split-half internal consistency reliability $\\mathrm{SB}=0.8920$.
''')
        i += 1
        continue

    # 4. Cohort S089 note
    if 'three recordings (S088, S092, S100) as natively sampled at 128 Hz;' in line:
        new_lines.append('''Every participant completed both baselines ($109\\times2=218$ resting recordings). The dataset audit identified three recordings (S088, S092, S100) as natively sampled at 128 Hz; these recordings bypass the 160-to-128-Hz resampling step. Subject S089, whose annotations are documented as inconsistent in literature, was audited and handled through a verified run mapping. No participant was excluded, so the analytic cohort is $N=109$.
''')
        # skip any following blank lines / old "No participant was excluded"
        i += 1
        while i < n and ('No participant was excluded' in lines[i] or lines[i].strip() == ''):
            if 'No participant was excluded' in lines[i]:
                i += 1
                break
            i += 1
        continue

    # 5. Target reliability distinction
    if 'Single-task targets show moderate split-half reliability' in line:
        new_lines.append('''Single-task targets show moderate split-half reliability ($\\mathrm{SB}=0.7908$ for Task 2, $0.8586$ for Task 4; $\\mathrm{ICC}(3,1)=0.6358$ and $0.6821$). The composite reaches $\\mathrm{SB}=0.8920$. This reported Spearman--Brown split-half reliability reflects internal consistency across trial partitions within the single recording session; it is not a longitudinal test--retest reliability estimate. Task 2 and Task 4 accuracies correlate across subjects ($r=0.5356$, 95\\% CI $[0.3865, 0.6575]$, $p=1.96\\times10^{-9}$; Spearman $\\rho=0.4886$; disattenuated $r=0.6277$, i.e., about $39.4\\%$ shared true variance), supporting cross-task construct validity (Fig.~\\ref{fig:target_reliability}). The composite ranges from $34.26\\%$ to $98.91\\%$ (mean $63.86\\%$, SD $14.69\\%$; quartile boundaries $53.7\\%$, $61.3\\%$, $72.7\\%$).
''')
        i += 1
        continue

    # 6. Target limits interpretation
    if 'The composite represents performance across two related but non-identical imagery tasks.' in line:
        new_lines.append('''The composite represents performance across two related but non-identical imagery tasks under this specific CSP--LDA decoder and these two tasks; it is not a general or decoder-independent measure of intrinsic BCI aptitude. Averaging the two balanced accuracies with equal weight is transparent and avoids fitting a target combination against the resting-state predictors. It does not imply that the tasks are interchangeable, nor does it identify an immutable aptitude trait. Balanced accuracy is less sensitive to class prevalence than accuracy, but remains subject to finite-trial uncertainty, signal quality, artifact rejection and CSP stability. Within-participant cross-validation reduces optimism but does not make the target error-free. The split-half result shows that the composite is more repeatable under the chosen trial partition than either component; it is not a test--retest estimate and does not make the target an immutable trait. A non-perfect cross-task correlation is expected because the tasks differ in imagery content, cortical recruitment and difficulty. Alternative, multivariate latent-variable targets should be pre-specified and validated independently to avoid tuning the target to the predictors.
''')
        # skip old lines of this paragraph
        i += 1
        while i < n and lines[i].strip() != '':
            i += 1
        continue

    # 7. Notch filter rationale
    if '\\item \\textbf{Notch filtering:}' in line and i < 250:
        new_lines.append('''    \\item \\textbf{Notch filtering:} 60-Hz notch for US line interference (second-order Butterworth, $Q = 30$), applied prior to the band-pass stage to attenuate line-noise harmonics and prevent spectral leakage or filter-edge ringing into sub-harmonics during polyphase anti-aliasing downsampling; it is retained in the frozen preprocessing configuration to ensure exact numerical reproducibility.
''')
        i += 1
        continue

    # 8. Graph sparsification details
    if '\\item \\textbf{Edges/adjacency:}' in line:
        new_lines.append('''    \\item \\textbf{Edges/adjacency:} the subject-specific alpha-band wPLI matrix ($64\\times64$) sparsified to its top 15\\% of edges ($\\approx 302$ of 2,016 pairs), with degree-1 protection so that no node is isolated. Edges are ranked by wPLI value over the 2,016 upper-triangular pairs of the symmetric matrix (diagonal entries excluded), and the top $\\lfloor0.15\\times2016\\rfloor=302$ are retained. In the event of tied wPLI values, ties are resolved deterministically by ascending channel index order. Degree-1 protection connects any node with zero retained edges to its single highest-wPLI partner. This sparsification is a within-subject deterministic rule and therefore does not require statistics from other subjects.
''')
        i += 1
        continue

    # 9. Leakage tuning description
    if '\\item \\textbf{Hyperparameter and stopping selection:}' in line:
        new_lines.append('''    \\item \\textbf{Hyperparameter and stopping selection:} Ridge $\\alpha$ and SVR $C$/$\\epsilon$ are the only hyperparameters tuned by nested 5-fold cross-validation inside the 108 training subjects. The random-forest configuration ($T=100, m_{\\text{try}}=\\lfloor\\sqrt{640}\\rfloor=25$) is fixed a priori (Sec.~\\ref{sec:models}), and GCN early stopping uses an inner validation split of the training pool for early stopping only. The held-out subject\'s target is never used for tuning, stopping, or ensemble weights; the hybrid weights are fixed a priori at $0.5/0.5$.
''')
        i += 1
        continue

    # 10. Table 3 description
    if '6. LOSO modeling & 108 training subjects / fold & One prediction' in line:
        new_lines.append('''6. LOSO modeling & 108 training subjects / fold & One prediction $\\hat y_i$ & Nested 5-fold inner CV for ridge/SVR; inner validation split for GCN early stopping; RF and ensemble weights fixed; zero exposure of the held-out subject.\\\\
''')
        i += 1
        continue

    # 11. Random forest mtry
    if 'A random forest~\\cite{breiman2001} averages' in line:
        new_lines.append('''A random forest~\\cite{breiman2001} averages $T=100$ regression trees grown on bootstrap resamples of the 640-D vector, $\\hat y_i=\\frac1T\\sum_t h_t(\\mathbf{x}_i)$, with unrestricted depth, minimum leaf size 1, $m_{\\text{try}}=\\lfloor\\sqrt{640}\\rfloor=25$ candidate features per split (the standard square-root heuristic of the 640 input features) and random seed 42.
''')
        i += 1
        continue

    # 12. Evaluation metrics units and p-values
    if 'mean absolute error $\\text{MAE}=\\frac1N\\sum_i|y_i-\\hat y_i|$, and RMSE.' in line:
        new_lines.append('''mean absolute error $\\text{MAE}=\\frac1N\\sum_i|y_i-\\hat y_i|$, and RMSE. MAE and RMSE are computed on the $[0,1]$ target scale and multiplied by 100 to report percentage points (pp) of balanced accuracy (e.g., $0.1049\\rightarrow10.49\\pp$); correlations ($r, \\rho$) and $R^2$ are dimensionless. We additionally report the cumulative distribution of absolute errors and the share of subjects in error bands ($\\le5$, $5$--$10$, $10$--$15$, $>15\\pp$).

Uncertainty intervals use subject-level bootstrap resampling (10,000 resamples, percentile 95\\% intervals) of the out-of-fold ledger, not of epochs. In the current frozen analysis release, bootstrap intervals are reported for the Primary GCN ($r\\in[0.2976,0.6044]$, $R^2\\in[+0.0403,+0.3487]$, and $\\text{MAE}\\in[9.02,11.90]\\pp$); comparable uncertainty intervals and paired model differences are not reported for all models in this release, so the model ranking carries no implication of equal statistical certainty across models. Pearson $p$-values are conventional two-sided tests against a zero-correlation null on the pooled out-of-fold ledger. Because LOSO predictions arise from overlapping training sets, these $p$-values do not account for dependence induced by shared training folds and are reported as descriptive association statistics rather than formal evidence of model superiority~\\cite{varoquaux2017}.
''')
        # skip old paragraph until empty line
        i += 1
        while i < n and not ('\\subsection{Interpretation of Association and Error}' in lines[i]):
            i += 1
        continue

    # 13. Table 4 header and values
    if '\\textbf{Rank} & \\textbf{Model} & \\textbf{Feature Representation}' in line:
        new_lines.append('''\\textbf{Rank} & \\textbf{Model} & \\textbf{Feature Representation} & \\textbf{Pearson $r$} & \\textbf{$p$-value} & \\textbf{Spearman $\\rho$} & \\textbf{$R^2$} & \\textbf{MAE (pp)} & \\textbf{RMSE (pp)}\\\\
\\midrule
\\textbf{1} & \\textbf{Hybrid Ensemble (GCN + RF)} & \\textbf{wPLI Graph + 640-D Spectral} & \\textbf{0.4716} & $\\mathbf{2.27\\times10^{-7}}$ & 0.4654 & \\textbf{+0.2221} & 10.49 & \\textbf{12.90}\\\\
2 & GCN Ensemble (Base + ResGCN) & Alpha wPLI + Dual-Band ResGCN & 0.4701 & $2.50\\times10^{-7}$ & \\textbf{0.4756} & +0.2187 & \\textbf{10.40} & 12.93\\\\
3 & Primary GCN & 64-ch PSD + Alpha wPLI Graph & 0.4615 & $4.40\\times10^{-7}$ & 0.4541 & +0.2119 & 10.44 & 12.98\\\\
4 & Refined ResGCN & Dual-Band (Alpha+Beta) Graph & 0.4579 & $5.55\\times10^{-7}$ & 0.4533 & +0.1981 & 10.49 & 13.10\\\\
5 & Random Forest & 640-D Relative Band Power & 0.4328 & $2.61\\times10^{-6}$ & 0.4280 & +0.1857 & 10.76 & 13.20\\\\
6 & SVR (RBF) & 640-D Relative Band Power & 0.3409 & $2.87\\times10^{-4}$ & 0.2921 & +0.0749 & 11.56 & 14.07\\\\
7 & Ridge Regression & 640-D Relative Band Power & 0.3500 & $1.91\\times10^{-4}$ & 0.3723 & $-0.0027$ & 11.52 & 14.65\\\\
8 & Mean Baseline & Training-fold mean & -- & -- & -- & $-0.0186$ & 11.96 & 14.76\\\\
''')
        # skip old table rows until \bottomrule
        i += 1
        while i < n and not ('\\bottomrule' in lines[i]):
            i += 1
        continue

    # 14. Results Section X-A text
    if 'The Primary GCN achieves $r=0.4615$' in line and i > 450:
        new_lines.append('''The Primary GCN achieves $r=0.4615$ ($p=4.40\\times10^{-7}$), $R^2=+0.2119$ and $\\text{MAE}=10.44\\pp$, i.e., a pooled $R^2$ of about $0.21$ out of fold. Its 95\\% bootstrap intervals are $r\\in[0.2976,0.6044]$, $R^2\\in[+0.0403,+0.3487]$ and $\\text{MAE}\\in[9.02,11.90]\\pp$ ($0.0902$--$0.1190$ on the $[0,1]$ target scale).

The Hybrid Ensemble has the highest Pearson $r$ ($0.4716$, $p=2.27\\times10^{-7}$), highest $R^2$ ($+0.2221$) and lowest RMSE ($12.90\\pp$). It is not best on every metric: the GCN Ensemble has the lowest MAE ($10.40\\pp$) and highest Spearman $\\rho$ ($0.4756$), and the Primary GCN also achieves a lower MAE ($10.44\\pp$) than the hybrid ($10.49\\pp$). The graph-based models and the random forest all have clearly higher pooled $R^2$ than ridge ($-0.0027$) and SVR ($+0.0749$). Ridge has a slightly higher $r$ than SVR but a lower $R^2$, illustrating why correlation alone is insufficient to assess predictive agreement on the target scale.

\\subsection{How to Read the Comparison}

The table reports point estimates and tests against a zero-correlation null, not paired tests of differences between models. The differences among the top four models ($r$ between $0.4579$ and $0.4716$, $R^2$ between $+0.1981$ and $+0.2221$, and MAE between $10.40$ and $10.49\\pp$) are small for 109 participants, where a few observations can move both correlation and squared-error statistics. Because paired model-difference uncertainty intervals were not prespecified in the current release, the leaderboard rank order should be treated as a descriptive summary of out-of-fold point performance rather than evidence of statistically established superiority.
''')
        # skip old X-A and X-B beginning
        i += 1
        while i < n and not ('The random forest result shows that useful information' in lines[i]):
            i += 1
        continue

    # 15. Discussion Model capacity Section XI-B
    if 'Only 109 independent subject-level input--target pairs exist' in line:
        new_lines.append('''The effective independent sample size is 109 participants, not the number of epochs or recordings: only 109 independent subject-level input--target pairs exist, regardless of how many epochs each contributes; treating epochs as independent examples would grossly overstate the effective sample size. Compact architectures were therefore preferred. In exploratory scaling runs, adding LayerNorm, Jumping Knowledge aggregation and high-capacity multi-head attention (384-D GAT heads, 24,641 parameters) overfitted the 108 training subjects ($r=0.2906$, $R^2=-0.0795$), whereas the compact 3-layer GCN with about $14\,000$ parameters generalized better, although even this model has roughly $14\,000$ trainable parameters against 108 training subjects, so claims about generalization are kept cautious. Because these runs used the same LOSO ledger, they form part of the model-selection history (Sec.~\\ref{sec:limits}).
''')
        i += 1
        continue

    # 16. Conclusion
    if 'and an equal-weight GCN + random forest hybrid reached the highest $r$ ($0.4716$)' in line:
        new_lines.append('''and an equal-weight GCN + random forest hybrid reached the highest $r$ ($0.4716$), highest $R^2$ ($+0.2221$), and lowest RMSE ($12.90\\pp$) among the evaluated models (its MAE was not the lowest). The association is moderate: the hybrid\'s median absolute error is $8.65\\pp$, almost one third of participants ($30.3\\%$, $n=33$ of 109) have errors above $15\\pp$, and predictions are compressed toward the cohort mean. Exploratory negative-control and graph-perturbation runs were not included in the quantitative conclusions because the initial runs were numerically unstable; they require a complete rerun under the identical frozen pipeline before any statement about graph specificity or chance-level behavior can be made. The work is a reproducible subject-independent benchmark and a source of hypotheses for prospective, externally validated studies; it does not support clinical or individual-level calibration decisions.
''')
        # skip old conclusion sentence
        i += 1
        while i < n and not ('\\section*{Acknowledgment}' in lines[i]):
            i += 1
        continue

    # 17. Biographies
    if '\\begin{IEEEbiography}' in line and i > 660:
        new_lines.append('''\\begin{IEEEbiography}[{\\IfFileExists{Author1.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{Author1.png}}{\\IfFileExists{figures/Author1.png}{\\includegraphics[width=1in,height=1.25in,clip,keepaspectratio]{figures/Author1.png}}{}}}]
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
\\end{IEEEbiography}
''')
        # skip old biographies until \EOD
        while i < n and not ('\\EOD' in lines[i]):
            i += 1
        continue

    new_lines.append(line)
    i += 1

out_text = ''.join(new_lines)

# Save to destination files
with open(r'C:\Users\Admin\Downloads\access.tex', 'w', encoding='utf-8') as f:
    f.write(out_text)

with open(r'manuscript_ieeeaccess_final.tex', 'w', encoding='utf-8') as f:
    f.write(out_text)

desktop_path = r'C:\Users\Admin\OneDrive\Desktop\results_cni\manuscript_ieeeaccess_revised.tex'
if os.path.exists(r'C:\Users\Admin\OneDrive\Desktop\results_cni'):
    with open(desktop_path, 'w', encoding='utf-8') as f:
        f.write(out_text)

print(f'Successfully processed! Output lines: {len(new_lines)}')
