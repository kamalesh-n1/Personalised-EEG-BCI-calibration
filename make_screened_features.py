"""Recompute features after +/-300 uV screening, using the repository's own feature functions."""
import sys
from pathlib import Path
import mne, numpy as np, pandas as pd

sys.path.insert(0, ".")
if not hasattr(np, "trapz"):  # spectral.py still looks up np.trapz, removed in NumPy 2.4
    np.trapz = np.trapezoid
from src.resting_state.spectral import compute_epoch_psd, extract_band_powers
from src.resting_state.connectivity import CONNECTIVITY_ESTIMATORS

for i in range(1, 110):
    s = f"S{i:03d}"
    for run in ("R01", "R02"):
        ep = mne.read_epochs(f"outputs/preprocessed/epochs/{s}_{run}_epochs-epo.fif", preload=True, verbose=False)
        keep = np.abs(ep.get_data()).max(axis=(1, 2)) <= 300e-6
        if not keep.any():
            print(f"{s} {run}: no epoch left, run skipped")
            continue
        ep = ep[np.flatnonzero(keep)]
        psd, freqs = compute_epoch_psd(ep)
        bp = extract_band_powers(psd, freqs)
        fd = Path(f"outputs/features_screened/stage6_{s.lower()}"); fd.mkdir(parents=True, exist_ok=True)
        pd.DataFrame({"channel": ep.ch_names, **{f"{b}_rel": v for b, v in bp["relative"].items()}}
                     ).to_csv(fd / f"{s}_{run}_band_powers.csv", index=False)
        cd = Path(f"outputs/connectivity_screened/stage7_{s.lower()}"); cd.mkdir(parents=True, exist_ok=True)
        W = CONNECTIVITY_ESTIMATORS["wpli"].compute(ep.get_data(), float(ep.info["sfreq"]), 8.0, 13.0)
        np.save(cd / f"{s}_{run}_alpha_wpli.npy", W)
