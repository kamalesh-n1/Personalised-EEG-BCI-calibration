# REFERENCE VERIFICATION SHEET (38 BIBLIOGRAPHY ENTRIES)

All 38 bibliography entries (`\bibitem{wolpaw2002}` through `\bibitem{varoquaux2017}`) are preserved in `01_tex_reference/access_revised.tex` (lines 625–704).

**Verified Corrections & Checks Required for Claude:**
1. **Restore Truncated References `[24]`–`[38]`:** `Cni_Research_paper_10.pdf` truncated at `[23]`. Restore all 38 entries verbatim from `access_revised.tex`.
2. **Fix Reference `[25]` (`\bibitem{velickovic2018}`):** Ensure author name uses proper LaTeX accents: `P. Veli\v{c}kovi\'c \textit{et al.}` (not broken UTF-8).
3. **Caicedo-Acosta et al. `[22]` (`\bibitem{caicedo2021}`):** *Sensors*, vol. 21, no. 6, Art. no. 1932, 2021, `doi: 10.3390/s21061932`. Ensure Table 1, Sec. I, and Sec. XI-B describe their sample size, databases, and pre-cue/short-window connectivity setup consistently without contradicting each other.
4. **Lee et al. `[23]` (`\bibitem{lee2020}`):** *Front. Hum. Neurosci.*, vol. 14, Art. no. 321, 2020, `doi: 10.3389/fnhum.2020.00321`, sample size `N = 54`.
5. **12 DOIs Added in Revision:** Verified present in `access_revised.tex` for Zhang 2015a, Zhang 2015b, Bamdadian 2014, Cui 2023, Hamedi 2016, Khademi 2023, Wang 2024, Saibene 2024, Saibene 2023, Sun 2023, Xue 2024, Shi 2024.
6. **Do not invent DOIs** for ICLR conference proceedings (`kipf2017`, `velickovic2018`), `blankertz2008`, `jeunet2016`, `singh2021`, or `hamilton2017`.
