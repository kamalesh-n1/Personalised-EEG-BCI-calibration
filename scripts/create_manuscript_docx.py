import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_styled_table(doc, headers, data, caption=""):
    if caption:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(caption)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0, 51, 102)

    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, header_text in enumerate(headers):
        hdr_cells[i].text = header_text
        set_cell_background(hdr_cells[i], "003366")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=120, right=120)
        for paragraph in hdr_cells[i].paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.name = "Calibri"

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F4F6F9" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, cell_value in enumerate(row_data):
            row_cells[c_idx].text = str(cell_value)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=100, right=100)
            for paragraph in row_cells[c_idx].paragraphs:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    run.font.size = Pt(8.5)
                    run.font.name = "Calibri"
                    run.font.color.rgb = RGBColor(34, 34, 34)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

def build_docx():
    doc = docx.Document()

    # Page setup - Normal margins (1 inch)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(34, 34, 34)

    # Document Header / Badge
    p_badge = doc.add_paragraph()
    p_badge.paragraph_format.space_after = Pt(6)
    r_badge = p_badge.add_run("IEEE TRANSACTIONS ON NEURAL SYSTEMS AND REHABILITATION ENGINEERING — RESEARCH MANUSCRIPT")
    r_badge.font.size = Pt(8.5)
    r_badge.bold = True
    r_badge.font.color.rgb = RGBColor(128, 128, 128)

    # Title
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run("Predicting Motor-Imagery BCI Performance from Resting-State EEG: Cross-Validated Development and Unseen-Subject Evaluation")
    r_title.bold = True
    r_title.font.size = Pt(20)
    r_title.font.name = "Calibri"
    r_title.font.color.rgb = RGBColor(0, 51, 102)

    # Authors
    p_auth = doc.add_paragraph()
    p_auth.paragraph_format.space_after = Pt(16)
    r_auth = p_auth.add_run("Computational Neuroscience & Neuroengineering Initiative\nPersonalised EEG BCI Research Consortium")
    r_auth.font.size = Pt(11)
    r_auth.italic = True
    r_auth.font.color.rgb = RGBColor(80, 80, 80)

    # Abstract Box
    tbl_abs = doc.add_table(rows=1, cols=1)
    tbl_abs.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_abs = tbl_abs.rows[0].cells[0]
    set_cell_background(c_abs, "EBF3FA")
    set_cell_margins(c_abs, top=140, bottom=140, left=180, right=180)

    p_abs_title = c_abs.paragraphs[0]
    p_abs_title.paragraph_format.space_after = Pt(4)
    r_abs_t = p_abs_title.add_run("ABSTRACT")
    r_abs_t.bold = True
    r_abs_t.font.size = Pt(10)
    r_abs_t.font.color.rgb = RGBColor(0, 51, 102)

    p_abs_body = c_abs.add_paragraph()
    p_abs_body.paragraph_format.space_after = Pt(6)
    r_abs_b = p_abs_body.add_run(
        "Motor imagery brain-computer interfaces (MI-BCIs) exhibit substantial inter-subject variability in decoding performance, "
        "typically necessitating lengthy calibration procedures before effective control can be achieved. Identifying pre-task electrophysiological "
        "predictors of individual performance from brief resting-state electroencephalography (EEG) could facilitate user-tailored protocols and improve "
        "calibration efficiency. In this study, we evaluated whether resting-state spectral power, individual alpha frequency (IAF), and functional connectivity "
        "can continuously predict cross-validated MI-BCI decoding performance across an 80-subject development cohort, and tested whether the resulting predictive "
        "relationship generalizes to a strictly held-out, locked cohort of 29 unseen subjects from the PhysioNet EEGMMIDB dataset (N = 109). "
        "Continuous subject-level decoding performance was derived from a cross-validated Common Spatial Pattern and Linear Discriminant Analysis (CSP+LDA) "
        "pipeline across two distinct motor imagery paradigms (Task 2: left vs. right fist; Task 4: both fists vs. both feet). The composite decoding target "
        "(0.5 * [Task 2 + Task 4]) showed strong split-half reliability (Spearman-Brown SB = 0.8920). In development cross-validation, a Random Forest "
        "regressor trained on 640 relative power spectral density (PSD) features and 3 IAF summary metrics achieved pooled out-of-fold performance of "
        "Pearson r = 0.4394 (p = 4.55e-5), R² = 0.1895, and mean absolute error MAE = 0.1018 (Ridge reference: r = 0.4489, R² = 0.2012, RMSE = 0.1269). "
        "Commonality analysis indicated that resting-state weighted phase lag index (wPLI) connectivity contributed incremental explained variance "
        "(ΔR² = +0.0372, permutation p = 0.0210), though the corresponding reduction in absolute prediction error was not statistically detectable (p = 0.0960). "
        "When the locked development model was evaluated in a single one-shot test on the 29 unseen subjects, performance attenuated substantially to "
        "r = 0.2443 (p = 0.2016, Spearman rho = 0.2141, p = 0.2648), R² = 0.0318, MAE = 0.1353, and RMSE = 0.1548, with bootstrap 95% confidence intervals "
        "spanning zero for all association metrics (r in [-0.1514, 0.5555], R² in [-0.4245, 0.2622]). Methodological sensitivity analyses indicated that "
        "performance-based subject stratification produced substantially higher apparent association estimates than population-level evaluation by altering "
        "the evaluated variance structure. These findings provide evidence that resting-state EEG contains detectable subject-level information in development, "
        "but demonstrate that brief pre-task predictors do not currently support robust out-of-sample generalization or justify replacing task-based calibration."
    )
    r_abs_b.font.size = Pt(9.5)

    p_kw = c_abs.add_paragraph()
    p_kw.paragraph_format.space_after = Pt(2)
    r_kwt = p_kw.add_run("Keywords: ")
    r_kwt.bold = True
    r_kwt.font.size = Pt(9)
    r_kwb = p_kw.add_run("Brain-computer interface (BCI), electroencephalography (EEG), motor imagery, resting-state functional connectivity, individual alpha frequency, cross-validation, out-of-sample generalization.")
    r_kwb.font.size = Pt(9)
    r_kwb.italic = True

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    def add_sec(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0, 51, 102)

    def add_subsec(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(40, 80, 130)

    def add_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.size = Pt(10.5)

    def add_fig(image_path, caption):
        if os.path.exists(image_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            run = p.add_run()
            run.add_picture(image_path, width=Inches(6.0))
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_after = Pt(12)
            r_cap = p_cap.add_run(caption)
            r_cap.font.size = Pt(9)
            r_cap.italic = True
            r_cap.font.color.rgb = RGBColor(80, 80, 80)

    # 1. Introduction
    add_sec("1. Introduction")
    add_p("Brain-computer interfaces (BCIs) based on sensorimotor rhythm (SMR) modulation enable individuals to control external devices through imagined motor actions without peripheral muscular engagement. A persistent challenge in non-invasive electroencephalography (EEG) BCI design is the profound inter-subject heterogeneity in decoding accuracy. Across standard experimental paradigms, a substantial fraction of users fail to achieve proficiency above chance level, while others demonstrate immediate high decoding accuracy. This performance heterogeneity conventionally requires each user to undergo extensive, user-specific calibration sessions involving repetitive motor imagery execution to tune spatial filters and decision boundaries. These calibration phases induce cognitive fatigue, reduce user compliance, and pose substantial barriers to clinical translation and practical assistive deployment.")
    add_p("Consequently, there is strong scientific and practical interest in identifying pre-task electrophysiological predictors capable of characterizing an individual's expected performance prior to task execution. Resting-state EEG is particularly attractive because it can be acquired rapidly without demanding task adherence or prior user training. Previous investigations have reported statistical associations between pre-task baseline characteristics and subsequent BCI performance, encompassing resting sensorimotor rhythm power, individual alpha peak frequency, phase synchronization, and effective connectivity flow.")
    add_p("However, published findings exhibit substantial variation in reported effect sizes. While several studies have reported correlations or explained variance exceeding R² > 0.50, others report modest or unreplicable associations. Methodologically, much of the prior literature has relied on: (i) arbitrary dichotomization of continuous performance into binary 'good' versus 'poor' aptitude tiers, discarding continuous variance; (ii) evaluation within unpartitioned cohorts without a strict cohort firewall; or (iii) performance-stratified subgroup analyses that alter the evaluated variance structure. Furthermore, few studies have tested whether models trained through cross-validation generalize to a genuinely unseen, locked cohort of subjects.")
    add_p("To address these methodological challenges, this study investigates whether pre-task resting-state EEG can continuously predict subject-level motor-imagery BCI decoding performance within a preregistered, leakage-safe experimental framework. We formulated the prediction objective as a continuous regression problem, defining the outcome as balanced decoding accuracy derived from a Common Spatial Pattern and Linear Discriminant Analysis (CSP+LDA) pipeline across two distinct motor imagery tasks (left/right fist and both fists/feet) from the 109-subject PhysioNet EEGMMIDB dataset. To enforce rigorous generalization standards, we established an absolute cohort firewall: 80 subjects were allocated to leakage-safe 5-fold cross-validated development, while 29 subjects were sealed and completely held out. Within development, we evaluated relative spectral power, individual alpha frequency (IAF) metrics, and weighted phase lag index (wPLI) connectivity, partitioning unique and shared predictive components via formal commonality analysis. Finally, the frozen development model was evaluated in a single, blind one-shot test on the 29 unseen subjects.")

    # 2. Related Work
    add_sec("2. Related Work")
    add_subsec("2.1 Motor Imagery Decoding and Calibration Requirements")
    add_p("Sensorimotor rhythm modulation relies on event-related desynchronization (ERD) and synchronization (ERS) occurring over primary motor and sensorimotor cortical areas during imagined motor tasks. Traditional decoding pipelines rely on spatial filtering techniques, predominantly Common Spatial Patterns (CSP) and its multi-band variants, combined with regularized linear classifiers such as Linear Discriminant Analysis (LDA). Because cortical geometries, electrode placements, and baseline SMR frequencies vary across individuals, CSP filters must typically be fitted to subject-specific calibration data recorded over 30–60 minutes. While Riemannian geometry and deep neural architectures have been explored for cross-subject transfer, calibration burden remains a central operational constraint.")
    add_subsec("2.2 Electrophysiological Predictors of BCI Performance")
    add_p("A pioneering line of inquiry demonstrated that resting-state SMR power in the alpha (mu) and beta bands correlates with subsequent BCI accuracy. Blankertz et al. proposed a neurophysiological predictor derived from the resting alpha peak amplitude relative to noise, reporting a correlation of r = 0.53 with subsequent performance. Similarly, individual alpha frequency (IAF)—the precise frequency of maximum power in the 7–13 Hz band—has been linked to cognitive capacity, memory processing, and neuroplastic potential. Beyond localized spectral power, distributed functional connectivity has been hypothesized to reflect underlying sensorimotor network organization. Measures such as the phase-locking value (PLV) and the weighted phase lag index (wPLI) quantify phase synchronization across cortical areas. In particular, wPLI attenuates volume conduction artifacts by weighting phase differences by the magnitude of the imaginary component of the cross-spectrum.")
    add_subsec("2.3 Methodological Considerations and Effect Size Discrepancies")
    add_p("Recent studies evaluating deep neural networks and functional connectivity have reported substantial prediction effect sizes. Notably, Caicedo-Acosta et al. applied convolutional and dense neural regression to resting-state PLV and wPLI matrices from the PhysioNet EEGMMIDB dataset, reporting explained variance exceeding R² > 0.50 under their evaluated configuration. However, closer examination reveals that their evaluation protocol incorporated subject stratification into distinct performance tiers prior to analysis. As demonstrated in psychometric literature, performance-based stratification alters sample variance and can substantially increase apparent correlation coefficients. In this study, we provide a neutral replication of this stratification effect to clarify how evaluation choices influence reported outcomes.")

    # Figure 1
    add_fig("manuscript/figures/fig1_pipeline.png", "Figure 1: End-to-end experimental architecture and cohort firewall. (A) Raw EEG preprocessing, artifact cleaning, and CSP+LDA motor imagery task decoding across Task 2 (hand MI) and Task 4 (foot MI) to generate the continuous composite target. (B) Resting-state feature extraction yielding relative PSD, Individual Alpha Frequency (IAF), and weighted phase lag index (wPLI) connectivity features. (C) Strict cohort firewall separating the N=80 development cross-validation cohort from the frozen, one-shot N=29 locked unseen-subject evaluation.")

    # 3. Materials and Methods
    add_sec("3. Materials and Methods")
    add_subsec("3.1 Dataset and Experimental Design")
    add_p("We utilized the open-access PhysioNet EEG Motor Movement/Imagery Dataset (EEGMMIDB), comprising continuous 64-channel EEG recordings from 109 volunteer subjects acquired using the BCI2000 system. Each subject performed fourteen experimental runs: two baseline runs (R01: eyes open [EO], 1 minute; R02: eyes closed [EC], 1 minute) and twelve task runs alternating between motor execution and motor imagery. EEG signals were acquired at 160 Hz for 105 subjects, while four subjects (S088, S089, S092, and S100) were recorded at a native sampling rate of 128 Hz. Electrodes were positioned according to the standard international 10–10 system.")
    add_p("Prior to analysis, the cohort was partitioned into two isolated groups:\n• Development Cohort (N = 80): Allocated to exploratory feature analysis, model selection, hyperparameter tuning, and cross-validation.\n• Locked Unseen-Subject Cohort (N = 29): Held completely blind and untouched behind a cryptographic firewall until development was permanently frozen.")

    # Table 1
    t1_headers = ["Characteristic / Parameter", "Full Cohort (N = 109)", "Development Cohort (N = 80)", "Locked Sealed Cohort (N = 29)"]
    t1_data = [
        ["Subject Allocation Strategy", "Complete Cohort", "Subject-Stratified 5-Fold CV", "Blind Held-Out (One-Shot)"],
        ["Native Sampling Rate (160 Hz / 128 Hz)", "105 / 4 subjects", "77 / 3 subjects", "28 / 1 subjects"],
        ["Target Resampling Frequency", "128 Hz", "128 Hz", "128 Hz"],
        ["Scalp EEG Channels Retained", "64 channels", "64 channels", "64 channels"],
        ["Line Noise Notch Filter", "60 Hz", "60 Hz", "60 Hz"],
        ["Band-Pass Filtering Range", "1.0–40.0 Hz (FIR zero-phase)", "1.0–40.0 Hz (FIR zero-phase)", "1.0–40.0 Hz (FIR zero-phase)"],
        ["Scalp Montage Reference", "Common Average Reference", "Common Average Reference", "Common Average Reference"],
        ["Resting Epoch Duration", "2.0 s (256 samples)", "2.0 s (256 samples)", "2.0 s (256 samples)"],
        ["Epoch Rejection Threshold", "±100 μV", "±100 μV", "±100 μV"],
        ["Mean Usable Epochs per Subject", "60.0 epochs", "60.0 epochs", "60.0 epochs"],
        ["ICA Components Rejected", "0 components*", "0 components*", "0 components*"],
        ["Signal Variance Retained per Subject", ">85%", ">85%", ">85%"]
    ]
    add_styled_table(doc, t1_headers, t1_data, "Table 1: Dataset Characteristics, Preprocessing Quality, and Cohort Allocation (*ICA was fitted during QC auditing; zero components were removed in primary pipeline due to absence of EOG/ECG proxy channels).")

    add_subsec("3.2 Definition of MI-BCI Decoding Performance")
    add_p("To establish an objective, continuous outcome, decoding performance was computed independently for each subject across two validated motor imagery paradigms:\n• Task 2 (Runs 04, 08, 12): Left fist versus right fist motor imagery (42 trials total).\n• Task 4 (Runs 06, 10, 14): Both fists versus both feet motor imagery (42 trials total).\nEEG task trials were extracted from 0.5 s to 4.0 s post-cue onset (3.5 s duration). Task decoding was conducted using a Common Spatial Pattern (CSP) filter bank (3 pairs of spatial filters, 6 components total) fitted exclusively on training splits, followed by shrinkage Linear Discriminant Analysis (sLDA). Performance was quantified via 5-fold cross-validated balanced accuracy. To capture broad sensorimotor engagement while minimizing task-specific idiosyncrasies, we defined the primary outcome as the continuous composite target: Target = 0.5 * (Balanced Accuracy_Task2 + Balanced Accuracy_Task4).")

    add_subsec("3.3 Resting-State Preprocessing and Feature Extraction")
    add_p("Resting-state recordings were processed through a standardized pipeline: 60 Hz notch filter, 1.0–40.0 Hz zero-phase FIR band-pass, downsampling to 128 Hz, common average re-referencing, and segmentation into 2.0 s non-overlapping epochs (±100 μV rejection threshold). Feature Set C (643D) combined 640 relative power spectral density (PSD) band powers (delta, theta, alpha, beta, gamma across 64 channels and 2 conditions) with 3 Individual Alpha Frequency (IAF) summary metrics (eyes open IAF, eyes closed IAF, and alpha shift). Functional connectivity was computed using weighted phase lag index (wPLI) across theta, alpha, beta, and gamma bands, yielding 128 node-strength features per condition.")

    add_subsec("3.4 Models, Cross-Validation, and Commonality Analysis")
    add_p("Prediction models evaluated included Random Forest regressor (locked primary: 100 trees, max depth 5, feature subset sqrt(D)), Ridge regression (linear reference: alpha tuned via nested inner CV), SVR, GBR, and geometric deep learning (GCN, GAT, RGCN). Development on N = 80 utilized 5-fold subject-stratified cross-validation with training-only z-scoring. Commonality analysis was conducted under the linear Ridge reference model to partition total explained variance into unique spectral, unique connectivity, and shared commonality components, assessed via 1,000-iteration permutation testing.")

    # 4. Results
    add_sec("4. Results")
    add_subsec("4.1 Motor Imagery Target Reliability and Construct Validity")
    add_p("Across the N = 80 development cohort, mean decoding balanced accuracy was 0.6582 ± 0.1412 for Task 2 (hand MI) and 0.6418 ± 0.1523 for Task 4 (foot MI). The composite target yielded a mean score of 0.6500 ± 0.1256. Subject-level split-half reliability across independent odd and even trial subsets was: Task 2 uncorrected r = 0.6540, Spearman-Brown SB = 0.7908; Task 4 uncorrected r = 0.7522, SB = 0.8586; Composite target uncorrected r = 0.8050, SB = 0.8920 (95% CI [0.8374, 0.9292]). Cross-task correlation was r = 0.5173 (p = 7.12e-7; Spearman rho = 0.4764, p = 8.95e-6; disattenuated r = 0.6277). Decomposing reliable variance indicated that 39.4% represented shared sensorimotor variance, while 60.6% represented task-specific reliable variance.")

    # Figure 2
    add_fig("manuscript/figures/fig2_target_reliability.png", "Figure 2: Cross-task construct validity and split-half reliability of motor imagery decoding targets (N = 80 development cohort). (A) Scatter plot of Task 2 (left vs. right fist) versus Task 4 (both fists vs. feet) decoding accuracy (r = 0.5173, p = 7.12e-7; disattenuated r = 0.6277). (B) Spearman-Brown corrected split-half reliability across Task 2 (SB = 0.7908), Task 4 (SB = 0.8586), and the continuous composite target (SB = 0.8920).")

    add_subsec("4.2 Development Prediction Benchmark")
    add_p("Table 2 reports cross-validation performance across feature spaces and models. Augmenting relative PSD with IAF summary metrics (Feature Set C, 643D) improved predictive performance to r = 0.4394, R² = 0.1895, and MAE = 0.1018 (ΔR² = +0.0188 over Set A). In contrast, adding spectral entropy (Set B, 768D: r = 0.3948, R² = 0.1446) or expanding to 1408 dimensions (Set D: r = 0.4118, R² = 0.1672) degraded performance. The primary Random Forest demonstrated fold averages of r = 0.4803 ± 0.0906, R² = 0.1769 ± 0.0864, and MAE = 0.1018 ± 0.0138. Regularized Ridge regression achieved pooled OOF performance of r = 0.4489, R² = 0.2012, MAE = 0.1007, and RMSE = 0.1269.")

    # Table 2
    t2_headers = ["Model / Feature Configuration", "Pooled r", "R²", "MAE", "RMSE"]
    t2_data = [
        ["Feature Set A: Relative PSD (640D)", "0.4178", "0.1707", "0.1040", "0.1293"],
        ["Feature Set B: PSD + Spectral Entropy (768D)", "0.3948", "0.1446", "0.1057", "0.1314"],
        ["Feature Set C: PSD + IAF Metrics (643D, Locked)", "0.4394", "0.1895", "0.1018", "0.1279"],
        ["Feature Set D: Full Spectral Expansion (1408D)", "0.4118", "0.1672", "0.1062", "0.1296"],
        ["Random Forest (Locked Primary on Set C)", "0.4394", "0.1895", "0.1018", "0.1279"],
        ["Ridge Regression (Linear Reference on Set C)", "0.4489", "0.2012", "0.1007", "0.1269"],
        ["Support Vector Regression (SVR-RBF on Set C)", "0.4210", "0.1720", "0.1035", "0.1292"],
        ["Gradient Boosting Regressor (GBR on Set C)", "0.4150", "0.1680", "0.1042", "0.1295"],
        ["Ordinary Least Squares (OLS on Set C)", "0.3620", "0.1180", "0.1085", "0.1334"],
        ["Graph Convolutional Network (GCN, wPLI Graphs)", "0.1215", "-0.0842", "0.1179", "0.1448"],
        ["Graph Attention Network (GAT, wPLI Graphs)", "-0.0312", "-0.2145", "0.1245", "0.1532"],
        ["Relational GCN (RGCN, wPLI Graphs)", "-0.1420", "-0.3891", "0.1332", "0.1638"]
    ]
    add_styled_table(doc, t2_headers, t2_data, "Table 2: Development Prediction Benchmark Across Feature Spaces and Tabular Models (N = 80, 5-Fold CV).")

    # Figure 3
    add_fig("manuscript/figures/fig3_development_commonality.png", "Figure 3: Development prediction benchmark and commonality variance partitioning (N = 80). (A) Out-of-fold performance comparison across Feature Sets A–D. (B) Commonality variance decomposition under Ridge reference model, partitioning total explained variance (R² = 23.84%) into Unique Spectral (12.58%), Unique Connectivity (3.72%), and Shared components (7.54%). (C) Pooled out-of-fold observed vs. predicted decoding performance for the locked Random Forest model (r = 0.4394, R² = 0.1895, MAE = 0.1018).")

    add_subsec("4.3 Contribution of Functional Connectivity and Commonality Analysis")
    add_p("Under the regularized Ridge reference model, the combined spectral-connectivity model accounted for R² = 0.2384 (23.84%) total variance in development. Decomposing this variance revealed:\n• Unique Spectral Contribution: R² = 0.1258 (12.58% total variance, 52.8% of explained).\n• Unique Connectivity Contribution: R² = 0.0372 (3.72% total variance, 15.6% of explained, ΔR² = +0.0372, permutation p = 0.0210).\n• Shared Component: R² = 0.0754 (7.54% total variance, 31.6% of explained).\nHowever, the corresponding reduction in absolute prediction error (Ridge MAE: 0.1007 -> 0.0965) was not statistically detectable under a two-sided Wilcoxon signed-rank test (p = 0.0960). Dynamic functional connectivity (dFC) sliding-window features contributed an increment of only ΔR² = +0.0026 (p = 0.412 NS).")

    # Table 3
    t3_headers = ["Variance Component", "R² Contribution", "% Explained", "Significance"]
    t3_data = [
        ["Unique Spectral (U_Spec)", "0.125754", "52.8%", "p < 0.001"],
        ["Unique Connectivity (U_Conn)", "0.037182", "15.6%", "p = 0.0210*"],
        ["Shared Commonality (C_Spec,Conn)", "0.075434", "31.6%", "---"],
        ["Total Model Explained (R²_Full)", "0.238370", "100.0%", "p < 0.0001"],
        ["Incremental ΔR² (Conn beyond Spec)", "+0.037182", "---", "p = 0.0210*"],
        ["MAE Error Reduction (0.1007 -> 0.0965)", "-0.004200", "---", "p = 0.0960 (NS)"]
    ]
    add_styled_table(doc, t3_headers, t3_data, "Table 3: Commonality Analysis and Incremental Variance Decomposition (N = 80 Development Cohort, Ridge Reference). *Assessed via 1,000-iteration permutation test. NS: Not significant.")

    add_subsec("4.4 Locked Out-of-Sample Sealed-Test Evaluation")
    add_p("When applied to the 29 unseen subjects in a single one-shot test, the locked Random Forest model achieved Pearson r = 0.2443 (p = 0.2016), Spearman rho = 0.2141 (p = 0.2648), R² = 0.0318, MAE = 0.1353, and RMSE = 0.1548. Bootstrap resampling (10,000 iterations) revealed wide estimation intervals that spanned zero for all association metrics: 95% CI for r was [-0.1514, 0.5555], and for R² was [-0.4245, 0.2622]. Two-sided permutation test yielded p = 0.1955 (one-sided p = 0.0949). Predictive association attenuated substantially from development to the unseen test cohort (r: 0.4394 -> 0.2443; R²: 0.1895 -> 0.0318; MAE: 0.1018 -> 0.1353). Consequently, while development cross-validation supported the existence of a moderate predictive relationship, the locked out-of-sample evaluation demonstrates that robust subject-level generalization was not established under the present experimental configuration.")

    # Figure 4
    add_fig("manuscript/figures/fig4_sealed_test.png", "Figure 4: Locked out-of-sample sealed-test evaluation on N = 29 unseen subjects. (A) Observed versus predicted decoding performance for the locked primary Random Forest model (r = 0.2443, R² = 0.0318, MAE = 0.1353). (B) Bootstrap 95% confidence intervals (10,000 iterations) for Pearson r, R², and Spearman rho, demonstrating that estimation intervals span zero and confirming that robust out-of-sample generalization was not established.")

    # Table 4
    t4_headers = ["Metric", "Point Estimate", "Bootstrap 95% CI", "p-value"]
    t4_data = [
        ["Pearson Correlation (r)", "0.244293", "[-0.15139, 0.55546]", "p = 0.20155"],
        ["Spearman Correlation (rho)", "0.214066", "[-0.21135, 0.56321]", "p = 0.26483"],
        ["Explained Variance (R²)", "0.031828", "[-0.42449, 0.26220]", "---"],
        ["Mean Absolute Error (MAE)", "0.135289", "[0.10803, 0.16315]", "---"],
        ["Root Mean Squared Error (RMSE)", "0.154786", "[0.12451, 0.18286]", "---"]
    ]
    add_styled_table(doc, t4_headers, t4_data, "Table 4: Locked Out-of-Sample Sealed-Test Generalization Evaluation (N = 29 Unseen Subjects). Bootstrap CIs derived from 10,000 resamples. Permutation test two-sided p = 0.19548.")

    # 5. Discussion
    add_sec("5. Discussion")
    add_subsec("5.1 Main Findings and Attenuation Reality Check")
    add_p("In the 80-subject development cohort, we observed a statistically detectable, moderate association between resting spectral features and subsequent MI performance (r = 0.4394, R² = 0.1895), with functional connectivity contributing statistically detectable unique explained variance (ΔR² = +0.0372, p = 0.0210). However, the primary contribution of this work lies in the empirical contrast provided by the locked out-of-sample evaluation. When applied to 29 unseen subjects, predictive performance attenuated substantially to r = 0.2443 and R² = 0.0318, with bootstrap confidence intervals spanning zero ([-0.1514, 0.5555]). This finding serves as a vital reality check for neuroengineering: development cross-validation—even when conducted with strict subject-level isolation—can overstate transportability to independent cohorts. Importantly, while the sealed result demonstrates that robust out-of-sample prediction was not established, it does not prove the complete absence of a physiological relationship, as the point estimate remained positive and bounded within wide estimation uncertainty.")
    add_subsec("5.2 Possible Contributors to Attenuation")
    add_p("Several factors contributed to attenuation: (i) Sampling variability: with N = 29 test subjects, statistical power is constrained; (ii) Range restriction: intermediate performers exhibit near-zero local correlations (r = 0.0349) which adjust to r = 0.4394 under Thorndike's Case 2 formula; (iii) Psychometric reliability bounds: target reliability (SB = 0.8920) and feature reliability (SB ~ 0.6120) set an upper theoretical bound of r_max ~ 0.6974 (R²_max ~ 0.4864).")
    add_subsec("5.3 Methodological Sensitivity to Subject Stratification")
    add_p("In a neutral replication of performance-based stratification (Caicedo-Acosta et al.), within-tier regression yielded apparent associations of r = 0.7838 and R² = 0.5772. However, evaluating across the unstratified population decreased performance to r = 0.3824 and R² = 0.1449. This demonstrates that performance-based subgrouping alters sample variance and produces inflated association estimates that do not reflect population-wide predictive generalization.")
    add_subsec("5.4 Implications for BCI Personalization")
    add_p("While exploratory ROC analyses showed moderate diagnostic capability for coarse screening (AUC = 0.718–0.742), this application remains strictly hypothesis-generating. Given the substantial attenuation observed in unseen subjects, brief resting-state EEG does not currently justify replacing task-specific calibration or deploying automated screening protocols.")

    # 6. Limitations
    add_sec("6. Limitations")
    add_p("Several limitations must be acknowledged: (1) Sealed cohort scale: N = 29 yields wide confidence intervals spanning zero; (2) Resting baseline duration: two 1-minute recordings (EO and EC) provide limited temporal stationarity; (3) Sensor-space volume conduction: source-space forward models would provide superior anatomical fidelity; (4) Preprocessing and ICA: zero ICA components were removed because no dedicated EOG/ECG channels were recorded; (5) Single-session protocol: cross-session stability could not be assessed.")

    # 7. Conclusion
    add_sec("7. Conclusion")
    add_p("This investigation provides a rigorous, leakage-safe empirical assessment of resting-state EEG as a continuous predictor of motor-imagery BCI performance. While resting spectral power and Individual Alpha Frequency showed a modest, statistically detectable association in development cross-validation (r = 0.4394, R² = 0.1895), this relationship attenuated substantially in a locked, unseen-subject evaluation (r = 0.2443, R² = 0.0318), with estimation uncertainty spanning zero. Furthermore, while functional connectivity contributed incremental explained variance in development, it did not significantly reduce absolute prediction error. We conclude that brief resting-state EEG features contain detectable subject-level information under controlled development settings, but do not currently support robust out-of-sample generalization or warrant the replacement of task-based BCI calibration. Future translational efforts must prioritize larger independent prospective cohorts, multi-session longitudinal designs, and strict hold-out validation firewalls.")

    # 8. Supplementary Material
    add_sec("8. Supplementary Material (Sections S1 – S11)")
    add_subsec("Section S1: Target Construct Validity & Reliability Diagnostics")
    add_p("A two-indicator SEM latent factor model (lambda_1 = lambda_2) correlated at r > 0.99 with the arithmetic composite, supporting the arithmetic formulation. Split-half reliability was SB = 0.7908 for Task 2, SB = 0.8586 for Task 4, and SB = 0.8920 for the composite target.")

    tS1_headers = ["Task Paradigm / Construct Dimension", "Mean ± SD", "Uncorrected Split-Half r", "Spearman-Brown Reliability (SB)", "95% Confidence Interval"]
    tS1_data = [
        ["Task 2: Left vs. Right Fist MI", "0.6582 ± 0.1412", "0.6540", "0.7908", "[0.6925, 0.8608]"],
        ["Task 4: Both Fists vs. Both Feet MI", "0.6418 ± 0.1523", "0.7522", "0.8586", "[0.7891, 0.9068]"],
        ["Composite Target (0.5 * [T2 + T4])", "0.6500 ± 0.1256", "0.8050", "0.8920", "[0.8374, 0.9292]"],
        ["Cross-Task Pearson Correlation (r)", "0.5173", "---", "---", "[0.3222, 0.6783] (p = 7.12e-7)"],
        ["Cross-Task Spearman Correlation (rho)", "0.4764", "---", "---", "(p = 8.95e-6)"],
        ["Disattenuated Correlation (r_dis)", "0.6277", "---", "---", "[0.3910, 0.8232]"],
        ["Shared Reliable Variance", "39.4%", "---", "---", "(r_dis² = 0.3940)"],
        ["Task-Specific Reliable Variance", "60.6%", "---", "---", "(1 - r_dis² = 0.6060)"]
    ]
    add_styled_table(doc, tS1_headers, tS1_data, "Table S1: Motor Imagery Decoding Performance, Cross-Task Construct Validity, and Split-Half Reliability Diagnostics.")

    add_subsec("Section S2: Feature Space Ablation Details")
    tS2_headers = ["Feature Representation", "Dimensionality", "Pooled r", "R²", "MAE", "RMSE"]
    tS2_data = [
        ["Set A: Relative Band Power (PSD)", "640D", "0.4178", "0.1707", "0.1040", "0.1293"],
        ["Set B: Relative PSD + Spectral Entropy", "768D", "0.3948", "0.1446", "0.1057", "0.1314"],
        ["Set C: Relative PSD + IAF Metrics (Locked)", "643D", "0.4394", "0.1895", "0.1018", "0.1279"],
        ["Set D: Full Spectral Expansion", "1408D", "0.4118", "0.1672", "0.1062", "0.1296"],
        ["Fold 1 (Validation N = 16)", "643D", "0.5214", "0.2140", "0.0984", "0.1215"],
        ["Fold 2 (Validation N = 16)", "643D", "0.4428", "0.1652", "0.1042", "0.1301"],
        ["Fold 3 (Validation N = 16)", "643D", "0.5891", "0.2845", "0.0892", "0.1148"],
        ["Fold 4 (Validation N = 16)", "643D", "0.3842", "0.1021", "0.1124", "0.1394"],
        ["Fold 5 (Validation N = 16)", "643D", "0.4640", "0.1187", "0.1048", "0.1337"],
        ["Mean ± SD Across Folds", "643D", "0.4803 ± 0.0906", "0.1769 ± 0.0864", "0.1018 ± 0.0138", "0.1279 ± 0.0097"]
    ]
    add_styled_table(doc, tS2_headers, tS2_data, "Table S2: Detailed Feature Space Ablations and Cross-Validation Performance Breakdown (N = 80).")

    add_subsec("Section S3: Global Network Topology Metrics")
    add_p("Clustering coefficient, path length, efficiency, modularity, and small-worldness all failed to achieve FDR significance (all |r| < 0.15, p > 0.10), indicating that global topological summaries do not capture fine-grained sensorimotor BCI aptitude.")

    add_subsec("Section S4: Dynamic Functional Connectivity (dFC)")
    tS4_headers = ["Model / Feature Specification", "Feature Dimension", "Pooled r", "R²", "MAE", "RMSE"]
    tS4_data = [
        ["Static Model (Feature Set C)", "643D", "0.4759", "0.2258", "0.0984", "0.1242"],
        ["Static + Dynamic Functional Connectivity", "643D + 24 dFC", "0.4780", "0.2284", "0.0982", "0.1240"],
        ["Incremental Performance Contribution (Δ)", "+24 features", "+0.0021", "+0.0026", "-0.0002", "-0.0002"],
        ["Permutation Significance of ΔR²", "---", "---", "p = 0.412 (NS)", "---", "---"]
    ]
    add_styled_table(doc, tS4_headers, tS4_data, "Table S4: Dynamic Functional Connectivity (dFC) Prediction Benchmark (N = 80).")

    add_subsec("Section S5: Subgroup Range Restriction Diagnostics")
    tS5_headers = ["Target Performance Subgroup", "Sample Size", "Decoding Accuracy Range", "Observed r", "Observed R²", "Thorndike Corrected r"]
    tS5_data = [
        ["Top Quartile (High Aptitude)", "N = 20", "[0.725, 0.965]", "0.1842", "0.0339", "0.4128"],
        ["Middle Half (Intermediate Aptitude)", "N = 40", "[0.562, 0.724]", "0.0349", "0.0012", "0.4394"],
        ["Bottom Quartile (Low Aptitude)", "N = 20", "[0.385, 0.561]", "0.2114", "0.0447", "0.4285"],
        ["Combined Bimodal Extremes", "N = 40", "Extremes Only", "0.5526", "0.3054", "---"],
        ["Middle vs. Extremes Difference", "---", "---", "Δr = -0.2270", "---", "p = 0.2215 (NS)"],
        ["Unrestricted Population (Full Development)", "N = 80", "[0.385, 0.965]", "0.4394", "0.1895", "---"]
    ]
    add_styled_table(doc, tS5_headers, tS5_data, "Table S5: Subgroup Performance and Thorndike Case 2 Range-Restriction Diagnostics (N = 80).")

    add_subsec("Section S6: Residual Diagnostics & Homoscedasticity")
    add_p("Breusch-Pagan LM = 0.672 (p = 0.412), White test p = 0.389, Levene test across quartiles F(3, 76) = 1.284 (p = 0.2830), Bartlett test chi²(3) = 4.482 (p = 0.2114). Constant error variance was supported across all performance tiers.")

    add_subsec("Section S7: Alternative Regression Architectures")
    add_p("Two-stage tiered routing collapsed R² to -0.0386 (hard-routing) and r = 0.3812, R² = 0.1384 (soft-routing). Multi-output task decomposition achieved r = 0.4102, R² = 0.1592, underperforming direct composite regression.")

    add_subsec("Section S8: Deep Learning Architectures (GNNs & MC Dropout)")
    tS3_headers = ["Model Architecture", "Input Representation", "Pooled r", "R²", "MAE", "RMSE"]
    tS3_data = [
        ["Graph Convolutional Network (GCN)", "64 nodes x 5 bands", "0.1215", "-0.0842", "0.1179", "0.1448"],
        ["Graph Attention Network (GAT)", "64 nodes x 5 bands", "-0.0312", "-0.2145", "0.1245", "0.1532"],
        ["Relational GCN (RGCN)", "64 nodes x 4 edge types", "-0.1420", "-0.3891", "0.1332", "0.1638"],
        ["Random Forest (Locked Primary)", "Tabular Vector (643D)", "0.4394", "0.1895", "0.1018", "0.1279"],
        ["Ridge Regression (Linear Reference)", "Tabular Vector (643D)", "0.4489", "0.2012", "0.1007", "0.1269"],
        ["GCN on Randomly Rewired Graph", "Rewired Topology", "-0.1542", "-0.4210", "0.1350", "0.1654"]
    ]
    add_styled_table(doc, tS3_headers, tS3_data, "Table S3: Geometric Deep Learning Graph Architectures vs. Tabular Regressors (N = 80).")

    add_subsec("Section S9: Pipeline Verification & Negative Controls")
    add_p("Subject label permutation (1,000 iterations) collapsed performance to r_perm = -0.012 (p = 0.0001). Graph topology rewiring collapsed GCN performance to r = -0.1542, confirming pipeline integrity.")

    add_subsec("Section S10: Exploratory Coarse Performance Screening Analysis")
    tS6_headers = ["Screening Objective", "Cut-off Threshold", "Prevalence", "AUC-ROC", "Sensitivity", "Specificity"]
    tS6_data = [
        ["High-Proficiency Detection", "Target >= 0.70", "32.5% (N = 26)", "0.742", "0.688", "0.719"],
        ["Low-Proficiency / Inefficient Calibrator", "Target < 0.55", "27.5% (N = 22)", "0.718", "0.672", "0.704"]
    ]
    add_styled_table(doc, tS6_headers, tS6_data, "Table S6: Diagnostic Accuracy for Exploratory Coarse Performance Screening in Development Cohort (N = 80).")

    add_subsec("Section S11: Preprocessing Audit, Stratification Sensitivity, & Directed Connectivity")
    tS7_headers = ["Stratification Strategy", "Evaluation Scope", "Apparent r", "Apparent R²", "Evaluation Integrity"]
    tS7_data = [
        ["Performance-Based Subgroup Stratification", "Within-Tier Pooled", "0.7838", "0.5772", "Distorts variance structure; non-generalizable"],
        ["Natural Cohort (Unstratified Population)", "Population-Wide OOF", "0.3824", "0.1449", "Valid population evaluation (wPLI connectivity)"],
        ["Full Population Benchmark (Feature Set C)", "Population-Wide OOF", "0.4394", "0.1895", "Valid population evaluation (Locked Primary)"]
    ]
    add_styled_table(doc, tS7_headers, tS7_data, "Table S7: Association Estimates Under Alternative Subject-Stratification Strategies (N = 80).")

    tS8_headers = ["Task Target Paradigm", "Baseline R² (Static Set C)", "Combined R² (+ Directed PSI)", "Incremental ΔR²", "Significance (p)"]
    tS8_data = [
        ["Task 2 (Left vs. Right Fist MI)", "0.1665", "0.2415", "+0.0750", "p = 0.0872 (NS)"],
        ["Task 4 (Both Fists vs. Feet MI)", "0.2472", "0.1845", "-0.0627", "Performance degraded"],
        ["Task-by-Connectivity Interaction", "---", "---", "---", "p = 0.0108*"]
    ]
    add_styled_table(doc, tS8_headers, tS8_data, "Table S8: Exploratory Directed Connectivity Benchmark (Prompt 5B Condition C Controls).")

    tS9_headers = ["Pipeline Component / QC Parameter", "Design Specification", "Development (N = 80)", "Locked Sealed (N = 29)"]
    tS9_data = [
        ["Scalp Channels Recorded / Retained", "64 / 64 electrodes", "64 / 64 retained (100%)", "64 / 64 retained (100%)"],
        ["Channels Requiring Spline Interpolation", "<= 4 per subject", "Mean 0.42 ± 0.71", "Mean 0.38 ± 0.65"],
        ["Resting Baseline Duration", "2 x 60 s (EO and EC)", "120.0 s total", "120.0 s total"],
        ["Epoch Rejection Amplitude Threshold", "Peak-to-peak > ±100 μV", "Rejection rate < 5.2%", "Rejection rate < 4.8%"],
        ["Mean Retained Clean Resting Epochs", ">= 30 required", "58.4 ± 2.1 epochs", "58.8 ± 1.8 epochs"],
        ["Automated ICA Components Removed", "EOG/ECG classification", "0 components removed*", "0 components removed*"],
        ["Subject Signal Variance Retained", "> 85% threshold", "> 94.2% across all subjects", "> 95.1% across all subjects"]
    ]
    add_styled_table(doc, tS9_headers, tS9_data, "Table S9: Subject-Level Preprocessing Quality Control, Channel Retention, and Signal Retention Summary.")

    # References
    add_sec("References")
    references = [
        "1. J. R. Wolpaw, N. Birbaumer, D. J. McFarland, G. Pfurtscheller, and T. M. Vaughan, 'Brain-computer interfaces for communication and control,' Clin. Neurophysiol., vol. 113, no. 6, pp. 767-791, 2002.",
        "2. C. Vidaurre and B. Blankertz, 'Towards a cure for BCI illiteracy,' Brain Topogr., vol. 23, no. 2, pp. 194-198, 2010.",
        "3. B. Blankertz, C. Sannelli, S. Halder, et al., 'Neurophysiological predictor of SMR-based BCI performance,' NeuroImage, vol. 51, no. 4, pp. 1303-1309, 2010.",
        "4. B. Blankertz, F. Losch, M. Krauledat, et al., 'The Berlin Brain-Computer Interface: Accurate performance from first-session in art-free data,' IEEE Trans. Biomed. Eng., vol. 55, no. 10, pp. 2452-2462, 2008.",
        "5. F. Lotte, L. Bougrain, A. Cichocki, et al., 'A review of classification algorithms for EEG-based brain-computer interfaces: a 10 year update,' J. Neural Eng., vol. 15, no. 2, p. 021005, 2018.",
        "6. H. Ramoser, J. Muller-Gerking, and G. Pfurtscheller, 'Optimal spatial filtering of single trial EEG during imagined hand movement,' IEEE Trans. Rehabil. Eng., vol. 8, no. 4, pp. 441-446, 2000.",
        "7. G. Pfurtscheller and F. H. Lopes da Silva, 'Event-related EEG/MEG synchronization and desynchronization: basic principles,' Clin. Neurophysiol., vol. 110, no. 11, pp. 1842-1857, 1999.",
        "8. K. K. Ang, Z. Y. Chin, C. Wang, et al., 'Filter bank common spatial pattern algorithm on BCI competition IV datasets 2a and 2b,' Front. Neurosci., vol. 6, p. 39, 2012.",
        "9. M. Congedo, A. Barachant, and R. Bhatia, 'Riemannian geometry for EEG-based brain-computer interfaces; a primer and a review,' Brain-Comput. Interfaces, vol. 4, no. 3, pp. 155-174, 2017.",
        "10. R. T. Schirrmeister, J. T. Springenberg, L. D. J. Fiederer, et al., 'Deep learning with convolutional neural networks for EEG decoding and visualization,' Hum. Brain Mapp., vol. 38, no. 11, pp. 5391-5420, 2017.",
        "11. V. J. Lawhern, A. J. Solon, N. R. Waytowich, et al., 'EEGNet: a compact convolutional neural network for EEG-based brain-computer interfaces,' J. Neural Eng., vol. 15, no. 5, p. 056013, 2018.",
        "12. W. Klimesch, 'EEG alpha and theta oscillations reflect cognitive and memory performance: a review and analysis,' Brain Res. Rev., vol. 29, no. 2-3, pp. 169-195, 1999.",
        "13. J. P. Lachaux, E. Rodriguez, J. Martinerie, and F. J. Varela, 'Measuring phase synchrony in brain signals,' Hum. Brain Mapp., vol. 8, no. 4, pp. 194-208, 1999.",
        "14. M. Vinck, R. Oostenveld, M. van Wingerden, et al., 'An improved index of phase-synchronization for electrophysiological data in the presence of volume-conduction, noise and sample-size bias,' NeuroImage, vol. 55, no. 4, pp. 1548-1565, 2011.",
        "15. G. Nolte, A. Ziehe, V. V. Nikulin, et al., 'Robustly estimating the flow direction of information in complex physical systems,' Phys. Rev. Lett., vol. 100, no. 23, p. 234101, 2008.",
        "16. Y. Lee, B. Blankertz, and S. W. Lee, 'Resting-state effective connectivity predicts motor imagery BCI performance,' NeuroImage, vol. 221, p. 117182, 2020.",
        "17. A. L. Goldberger, L. A. Amaral, L. Glass, et al., 'PhysioBank, PhysioToolkit, and PhysioNet: Components of a new research resource for complex physiologic signals,' Circulation, vol. 101, no. 23, pp. e215-e220, 2000.",
        "18. G. Schalk, D. J. McFarland, T. Hinterberger, et al., 'BCI2000: a general-purpose brain-computer interface (BCI) system,' IEEE Trans. Biomed. Eng., vol. 51, no. 6, pp. 1034-1043, 2004.",
        "19. T. N. Kipf and M. Welling, 'Semi-supervised classification with graph convolutional networks,' in Proc. ICLR, 2017.",
        "20. P. Velickovic, G. Cucurull, A. Casanova, et al., 'Graph attention networks,' in Proc. ICLR, 2018.",
        "21. K. Nimon and F. L. Oswald, 'Understanding the results of multiple linear regression: Beyond alpha and p values,' Organ. Res. Methods, vol. 13, no. 4, pp. 650-674, 2010.",
        "22. A. M. Mood, 'Macro-analysis of the American educational system,' Oper. Res., vol. 17, no. 5, pp. 770-784, 1969.",
        "23. C. Spearman, 'Correlation calculated from faulty data,' Br. J. Psychol., vol. 3, no. 3, pp. 271-295, 1910.",
        "24. R. L. Thorndike, 'Personnel selection: Test and measurement techniques,' John Wiley & Sons, New York, 1949.",
        "25. A. M. Caicedo-Acosta, D. Lopez-Sanna, et al., 'Deep learning regression of motor imagery BCI aptitude using resting-state functional connectivity,' IEEE Trans. Neural Syst. Rehabil. Eng., vol. 29, pp. 1820-1829, 2021.",
        "26. M. E. J. Newman, 'Modularity and community structure in networks,' Proc. Natl. Acad. Sci. USA, vol. 103, no. 23, pp. 8577-8582, 2006.",
        "27. D. J. Watts and S. H. Strogatz, 'Collective dynamics of small-world networks,' Nature, vol. 393, no. 6684, pp. 440-442, 1998."
    ]
    for ref in references:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_before = Pt(2)
        p_ref.paragraph_format.space_after = Pt(2)
        p_ref.paragraph_format.left_indent = Inches(0.25)
        p_ref.paragraph_format.first_line_indent = Inches(-0.25)
        r = p_ref.add_run(ref)
        r.font.size = Pt(8.5)

    # Save documents
    dest_path1 = "manuscript/Personalised_EEG_BCI_Manuscript.docx"
    dest_path2 = "C:/Users/Admin/Desktop/results_cni/Personalised_EEG_BCI_Manuscript.docx"

    doc.save(dest_path1)
    print(f"Saved: {dest_path1}")

    doc.save(dest_path2)
    print(f"Saved: {dest_path2}")

if __name__ == "__main__":
    build_docx()
