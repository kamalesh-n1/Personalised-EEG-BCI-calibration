"""Item 1: what were the resting features really computed from?
Run from the repository root (the folder that holds outputs/preprocessed/epochs)."""
from pathlib import Path
import mne, pandas as pd

rows = []
for f in sorted(Path("outputs/preprocessed/epochs").glob("S*_R0[12]_epochs-epo.fif")):
    ep = mne.read_epochs(f, preload=False, verbose=False)
    sub, run = f.name.split("_")[:2]
    row = dict(subject=sub, run=run, sfreq=ep.info["sfreq"], n_times=len(ep.times),
               custom_ref_applied=int(ep.info["custom_ref_applied"]))
    bp = Path(f"outputs/features/stage6_{sub.lower()}/{sub}_{run}_band_powers.csv")
    if bp.exists():
        d = pd.read_csv(bp)
        row["mean_rel_sum"] = d.filter(like="_rel").sum(axis=1).mean()
    rows.append(row)

if not rows:
    raise SystemExit("No resting epoch files found. Run this from the repository root.")
d = pd.DataFrame(rows)
d.to_csv("resting_sfreq_check.csv", index=False)
print(d.groupby(["sfreq", "custom_ref_applied"]).size())
if "mean_rel_sum" in d:
    print(d.groupby("sfreq").mean_rel_sum.describe())
print("At 128 Hz every relative-power sum should be 1.000. If sfreq is 128 but the sums are below 1,")
print("the stored features do not come from these epoch files.")
# custom_ref_applied = 0 is strong evidence against CAR, 1 means some reference was set.
