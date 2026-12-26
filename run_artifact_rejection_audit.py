import mne
import numpy as np
import pandas as pd
from pathlib import Path

def main():
    epochs_dir = Path("outputs/preprocessed/epochs")
    rows = []

    files = sorted(epochs_dir.glob("*_epochs-epo.fif"))
    print(f"Auditing {len(files)} resting-state epoch files...")

    for f in files:
        sub = f.name.split("_")[0]
        run = f.name.split("_")[1]
        
        eps = mne.read_epochs(f, preload=True, verbose=False)
        data = eps.get_data() # (n_epochs, n_channels, n_times) in Volts
        n_epochs = len(data)
        
        min_v = float(data.min())
        max_v = float(data.max())
        min_uv = min_v * 1e6
        max_uv = max_v * 1e6
        
        # Peak-to-peak per epoch across all channels
        ptp_per_epoch_uv = (data.max(axis=-1) - data.min(axis=-1)).max(axis=1) * 1e6
        # Max absolute amplitude per epoch across all channels
        max_abs_per_epoch_uv = np.abs(data).max(axis=(1, 2)) * 1e6
        
        row = {
            "subject_id": sub,
            "run": run,
            "n_epochs": n_epochs,
            "min_amplitude_V": min_v,
            "max_amplitude_V": max_v,
            "min_amplitude_uV": min_uv,
            "max_amplitude_uV": max_uv,
            "mean_ptp_uV": float(ptp_per_epoch_uv.mean()),
            "median_ptp_uV": float(np.median(ptp_per_epoch_uv)),
            "max_ptp_uV": float(ptp_per_epoch_uv.max()),
            "mean_abs_max_uV": float(max_abs_per_epoch_uv.mean()),
            "max_abs_max_uV": float(max_abs_per_epoch_uv.max()),
            # Rejection by Peak-to-Peak
            "ptp_reject_rate_50uV": float((ptp_per_epoch_uv > 50).sum() / n_epochs),
            "ptp_reject_rate_70uV": float((ptp_per_epoch_uv > 70).sum() / n_epochs),
            "ptp_reject_rate_100uV": float((ptp_per_epoch_uv > 100).sum() / n_epochs),
            "ptp_reject_rate_150uV": float((ptp_per_epoch_uv > 150).sum() / n_epochs),
            "ptp_reject_rate_200uV": float((ptp_per_epoch_uv > 200).sum() / n_epochs),
            "ptp_reject_rate_300uV": float((ptp_per_epoch_uv > 300).sum() / n_epochs),
            # Rejection by Absolute Threshold (|x| > threshold)
            "abs_reject_rate_50uV": float((max_abs_per_epoch_uv > 50).sum() / n_epochs),
            "abs_reject_rate_70uV": float((max_abs_per_epoch_uv > 70).sum() / n_epochs),
            "abs_reject_rate_100uV": float((max_abs_per_epoch_uv > 100).sum() / n_epochs),
            "abs_reject_rate_150uV": float((max_abs_per_epoch_uv > 150).sum() / n_epochs),
            "abs_reject_rate_200uV": float((max_abs_per_epoch_uv > 200).sum() / n_epochs),
            "abs_reject_rate_300uV": float((max_abs_per_epoch_uv > 300).sum() / n_epochs),
        }
        rows.append(row)

    df = pd.DataFrame(rows)
    out_csv = Path("artifact_rejection_audit_resting_218_recordings.csv")
    df.to_csv(out_csv, index=False)
    print(f"Saved {out_csv} ({len(df)} rows)")

    print("\n" + "=" * 60)
    print("COHORT-WIDE ARTIFACT REJECTION AUDIT (218 RESTING RECORDINGS)")
    print("=" * 60)
    print(f"Mean Peak-to-Peak (PtP): {df['mean_ptp_uV'].mean():.2f} uV")
    print(f"Median Peak-to-Peak (PtP): {df['median_ptp_uV'].median():.2f} uV")
    print(f"Min / Max Amplitudes: {df['min_amplitude_uV'].min():.2f} uV / {df['max_amplitude_uV'].max():.2f} uV")
    print("-" * 60)
    print(f"Average Rejection Rate at PtP > 50 uV:  {df['ptp_reject_rate_50uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at PtP > 70 uV:  {df['ptp_reject_rate_70uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at PtP > 100 uV: {df['ptp_reject_rate_100uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at PtP > 150 uV: {df['ptp_reject_rate_150uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at PtP > 200 uV: {df['ptp_reject_rate_200uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at PtP > 300 uV: {df['ptp_reject_rate_300uV'].mean()*100:.2f}%")
    print("-" * 60)
    print(f"Average Rejection Rate at |x| > 50 uV:  {df['abs_reject_rate_50uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at |x| > 70 uV:  {df['abs_reject_rate_70uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at |x| > 100 uV: {df['abs_reject_rate_100uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at |x| > 150 uV: {df['abs_reject_rate_150uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at |x| > 200 uV: {df['abs_reject_rate_200uV'].mean()*100:.2f}%")
    print(f"Average Rejection Rate at |x| > 300 uV: {df['abs_reject_rate_300uV'].mean()*100:.2f}%")
    print("=" * 60)

if __name__ == "__main__":
    main()
