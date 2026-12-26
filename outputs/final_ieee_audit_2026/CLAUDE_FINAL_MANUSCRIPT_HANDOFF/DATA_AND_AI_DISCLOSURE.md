# DATA AND CODE AVAILABILITY & AI DISCLOSURE SPECIFICATION

## Data and Code Availability
- **Raw Dataset:** PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB v1.0.0), `https://physionet.org/content/eegmmidb/1.0.0/`, DOI: `10.13026/C28G6P`. Raw EDF files are not redistributed in the repository; download instructions are provided in `README.md`.
- **Code & Frozen Ledgers Repository:** `https://github.com/kamalesh-n1/Personalised-EEG-BCI-calibration` (authoritative branch: `main`, synchronized with `revision-ieee-access`; archived prior branches preserved as tags `archive/v1-june-prototype`, `archive/v1-preprocessing-roadmap`, `archive/v2-gcn-calibration`).
- **Zenodo DOI:** **UNRESOLVED** — Authors must mint a Zenodo archive of the final tagged GitHub release before submission and insert `\fillin{Zenodo DOI}` into the Data and Code Availability section. Never cite only a mutable branch name or the old `Disgusting-Orange` handle.

## AI-Use Disclosure (IEEE Access Requirement)
Must explicitly state tools used, exact manuscript/code sections assisted, and level of human verification:
> "Generative AI assistants (Claude and Antigravity/Gemini) were used during manuscript preparation and technical auditing: specifically for drafting and restructuring LaTeX prose across Sections I–XII, verifying numerical tables against frozen CSV ledgers, generating Python scripts for statistical bootstrapping, sensitivity analyses, and figure plotting, and checking reference formatting. All experimental executions, statistical outputs, code modifications, and scientific claims were independently verified and approved by the authors, who take full responsibility for the content of this publication."
