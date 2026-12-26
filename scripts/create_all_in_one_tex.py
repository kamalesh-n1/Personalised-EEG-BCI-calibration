import os

# Read main.tex
with open("manuscript/main.tex", "r", encoding="utf-8") as f:
    main_content = f.read()

# Read supplementary.tex
with open("manuscript/supplementary.tex", "r", encoding="utf-8") as f:
    supp_content = f.read()

# In supplementary.tex, extract from \appendices to before \bibliographystyle
supp_body = ""
if "\\appendices" in supp_content:
    supp_body = supp_content.split("\\appendices")[1]
    if "\\bibliographystyle" in supp_body:
        supp_body = supp_body.split("\\bibliographystyle")[0]

# Replace \input{tables/...} with actual table contents in supplementary body
tables_dir = "manuscript/tables"
for table_file in os.listdir(tables_dir):
    if table_file.endswith(".tex"):
        tag = f"\\input{{tables/{table_file}}}"
        with open(os.path.join(tables_dir, table_file), "r", encoding="utf-8") as tf:
            tcontent = tf.read()
        supp_body = supp_body.replace(tag, tcontent)

# Define the direct thebibliography block so no external .bib or bibtex is needed
bib_block = r"""\begin{thebibliography}{27}

\bibitem{wolpaw2002}
J.~R. Wolpaw, N.~Birbaumer, D.~J. McFarland, G.~Pfurtscheller, and T.~M. Vaughan, ``Brain-computer interfaces for communication and control,'' \emph{Clinical Neurophysiology}, vol. 113, no.~6, pp. 767--791, 2002.

\bibitem{vidaurre2010}
C.~Vidaurre and B.~Blankertz, ``Towards a cure for BCI illiteracy,'' \emph{Brain Topography}, vol.~23, no.~2, pp. 194--198, 2010.

\bibitem{blankertz2008}
B.~Blankertz, R.~Tomioka, S.~Lemm, M.~Kawanabe, and K.-R. M{\"u}ller, ``Optimizing spatial filters for robust EEG single-trial analysis,'' \emph{IEEE Signal Processing Magazine}, vol.~25, no.~1, pp. 41--56, 2008.

\bibitem{lotte2018}
F.~Lotte, L.~Bougrain, A.~Cichocki, M.~Clerc, M.~Congedo, A.~Chouvatut, and F.~Yger, ``A review of classification algorithms for EEG-based brain-computer interfaces: a 10 year update,'' \emph{Journal of Neural Engineering}, vol.~15, no.~3, p. 031005, 2018.

\bibitem{ramoser2000}
H.~Ramoser, G.~R. M{\"u}ller-Putz, and G.~Pfurtscheller, ``Optimal spatial filtering of single trial EEG during imagined hand movement,'' \emph{IEEE Transactions on Rehabilitation Engineering}, vol.~8, no.~4, pp. 441--446, 2000.

\bibitem{blankertz2010}
B.~Blankertz, C.~Sannelli, S.~Halder, E.~M. Hammer, A.~K{\"u}bler, K.-R. M{\"u}ller, G.~Curio, and T.~Dickhaus, ``Neurophysiological predictor of SMR-based BCI performance,'' \emph{NeuroImage}, vol.~51, no.~4, pp. 1303--1309, 2010.

\bibitem{klimesch1999}
W.~Klimesch, ``EEG alpha and theta oscillations reflect cognitive and memory performance: a review and analysis,'' \emph{Brain Research Reviews}, vol.~29, no. 2--3, pp. 169--195, 1999.

\bibitem{vinck2011}
M.~Vinck, R.~Oostenveld, M.~van Wingerden, F.~Battaglia, and C.~M.~A. Pennartz, ``An improved index of phase-synchronization for electrophysiological data in the presence of volume-conduction, noise and sample-size bias,'' \emph{NeuroImage}, vol.~55, no.~4, pp. 1548--1565, 2011.

\bibitem{lachaux1999}
J.-P. Lachaux, E.~Rodriguez, J.~Martinerie, and F.~J. Varela, ``Measuring phase synchrony in brain signals,'' \emph{Human Brain Mapping}, vol.~8, no.~4, pp. 194--208, 1999.

\bibitem{nolte2008}
G.~Nolte, A.~Ziehe, V.~V. Nikulin, A.~Schl{\"o}gl, N.~Kr{\"a}mer, T.~Brismar, and K.-R. M{\"u}ller, ``Robustly estimating the flow of information in complex physical systems,'' \emph{Physical Review Letters}, vol. 100, no.~23, p. 234101, 2008.

\bibitem{lee2020}
M.-H. Lee, O.-Y. Kwon, Y.-D. Kim, H.-K. Kim, and S.-W. Lee, ``Predicting motor imagery performance from resting-state EEG using dynamic causal modeling,'' \emph{Frontiers in Human Neuroscience}, vol.~14, p. 321, 2020.

\bibitem{caicedo2021}
J.~Caicedo-Acosta, D.~R{\'{i}}os-Garc{\'{i}}a, A.~L{\'{o}}pez-Delis, C.~Cruz-Neira, and G.~R. M{\"u}ller-Putz, ``Deep neural regression prediction of motor imagery skills using EEG functional connectivity indicators,'' \emph{Sensors}, vol.~21, no.~6, p. 2191, 2021.

\bibitem{goldberger2000}
A.~L. Goldberger, L.~A.~N. Amaral, L.~Glass, J.~M. Hausdorff, P.~C. Ivanov, R.~G. Mark, J.~E. Mietus, G.~B. Moody, C.-K. Peng, and H.~E. Stanley, ``PhysioBank, PhysioToolkit, and PhysioNet: Components of a new research resource for complex physiologic signals,'' \emph{Circulation}, vol. 101, no.~23, pp. e215--e220, 2000.

\bibitem{schalk2004}
G.~Schalk, D.~J. McFarland, T.~Hinterberger, N.~Birbaumer, and J.~R. Wolpaw, ``BCI2000: A general-purpose brain-computer interface (BCI) system,'' \emph{IEEE Transactions on Biomedical Engineering}, vol.~51, no.~6, pp. 1034--1043, 2004.

\bibitem{pfurtscheller2001}
G.~Pfurtscheller and F.~H. Lopes~da Silva, ``Event-related EEG/MEG synchronization and desynchronization: basic principles,'' \emph{Clinical Neurophysiology}, vol. 110, no.~11, pp. 1842--1857, 1999.

\bibitem{ang2012}
K.~K. Ang, Z.~Y. Chin, C.~Wang, C.~Guan, and H.~Zhang, ``Filter bank common spatial pattern algorithm on BCI competition IV datasets 2a and 2b,'' \emph{Frontiers in Neuroscience}, vol.~6, p.~39, 2012.

\bibitem{congedo2017}
M.~Congedo, A.~Barachant, and R.~Bhatia, ``Riemannian geometry for EEG-based brain-computer interfaces; a primer and a review,'' \emph{Brain-Computer Interfaces}, vol.~4, no.~3, pp. 155--174, 2017.

\bibitem{schirrmeister2017}
R.~T. Schirrmeister, J.~T. Springenberg, L.~D.~J. Fiederer, M.~Glasstetter, K.~Eggensperger, M.~Tangermann, F.~Hutter, W.~Burgard, and T.~Ball, ``Deep learning with convolutional neural networks for EEG decoding and visualization,'' \emph{Human Brain Mapping}, vol.~38, no.~11, pp. 5391--5420, 2017.

\bibitem{lawhern2018}
V.~J. Lawhern, A.~J. Solon, N.~R. Waytowich, S.~M. Gordon, C.~P. Hung, and B.~J. Lance, ``EEGNet: A compact convolutional neural network for EEG-based brain-computer interfaces,'' \emph{Journal of Neural Engineering}, vol.~15, no.~5, p. 056013, 2018.

\bibitem{kipf2017}
T.~N. Kipf and M.~Welling, ``Semi-supervised classification with graph convolutional networks,'' in \emph{Proc. International Conference on Learning Representations (ICLR)}, 2017.

\bibitem{velickovic2018}
P.~Veli{\v{c}}kovi{\'{c}}, G.~Cucurull, A.~Casanova, A.~Romero, P.~Li{\`{o}}, and Y.~Bengio, ``Graph attention networks,'' in \emph{Proc. International Conference on Learning Representations (ICLR)}, 2018.

\bibitem{nimon2010}
K.~Nimon, M.~Lewis, R.~Kane, and R.~M. Haynes, ``An R package to compute commonality coefficients in the multiple measurement of correlation,'' \emph{Behavior Research Methods}, vol.~40, no.~2, pp. 457--460, 2008.

\bibitem{mood1969}
A.~M. Mood, ``Macro-analysis of the American educational system,'' \emph{Operations Research}, vol.~17, no.~5, pp. 770--784, 1969.

\bibitem{spearman1910}
C.~Spearman, ``Correlation calculated from faulty data,'' \emph{British Journal of Psychology}, vol.~3, no.~3, pp. 271--295, 1910.

\bibitem{thorndike1949}
R.~L. Thorndike, \emph{Personnel Selection: Test and Measurement Techniques}.\hskip 1em plus 0.5em minus 0.4em\relax New York: John Wiley \& Sons, 1949.

\end{thebibliography}"""

# Build all-in-one document:
# Replace \bibliographystyle and \bibliography with bib_block
# Then append \newpage \appendices and supp_body
# Then \end{document}

main_body = main_content.split(r"\bibliographystyle{IEEEtran}")[0].strip()

all_in_one = f"""{main_body}

{bib_block}

\\newpage
\\onecolumn
\\appendices

{supp_body.strip()}

\\end{{document}}
"""

out_path1 = "manuscript/Personalised_EEG_BCI_Manuscript_ALL_IN_ONE.tex"
out_path2 = "C:/Users/Admin/OneDrive/Desktop/results_cni/Personalised_EEG_BCI_Manuscript_ALL_IN_ONE.tex"

with open(out_path1, "w", encoding="utf-8") as f:
    f.write(all_in_one)

with open(out_path2, "w", encoding="utf-8") as f:
    f.write(all_in_one)

print(f"Created all-in-one LaTeX file:\n  {out_path1}\n  {out_path2}")
