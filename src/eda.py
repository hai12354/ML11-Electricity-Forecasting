"""Perform exploratory data analysis and hourly preprocessing."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "LD2011_2014.txt"
PROCESSED_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs"
NOTE_DIR = ROOT / "note"


def load_data(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(
        path,
        sep=";",
        decimal=",",
        index_col=0,
        parse_dates=True,
        na_filter=True,
    )
    frame.index = pd.to_datetime(frame.index)
    frame = frame.apply(pd.to_numeric, errors="raise")
    return frame


def save_plots(frame: pd.DataFrame) -> dict[str, Path]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    system_load = frame.sum(axis=1)

    fig, ax = plt.subplots(figsize=(14, 5))
    system_load.resample("D").sum().plot(ax=ax, color="#1565c0", linewidth=0.8)
    ax.set_title("Tong cong suat cua 370 khach hang theo ngay")
    ax.set_xlabel("Ngay")
    ax.set_ylabel("kWh")
    fig.tight_layout()
    daily_path = OUTPUT_DIR / "eda_daily_load.png"
    fig.savefig(daily_path, dpi=150)
    plt.close(fig)

    hourly_profile = frame.sum(axis=1).groupby(lambda timestamp: timestamp.hour).mean()
    fig, ax = plt.subplots(figsize=(10, 5))
    hourly_profile.plot(ax=ax, marker="o", color="#ef6c00")
    ax.set_title("Bien dong cong suat trung binh theo gio trong ngay")
    ax.set_xlabel("Gio")
    ax.set_ylabel("kWh trung binh")
    ax.set_xticks(range(24))
    fig.tight_layout()
    hourly_path = OUTPUT_DIR / "eda_hourly_profile.png"
    fig.savefig(hourly_path, dpi=150)
    plt.close(fig)

    monthly_profile = system_load.resample("ME").sum()
    fig, ax = plt.subplots(figsize=(13, 5))
    monthly_profile.plot(ax=ax, marker="o", color="#00897b", linewidth=1.5)
    ax.set_title("Tong cong suat theo thang")
    ax.set_xlabel("Thang")
    ax.set_ylabel("kWh")
    fig.tight_layout()
    monthly_path = OUTPUT_DIR / "eda_monthly_load.png"
    fig.savefig(monthly_path, dpi=150)
    plt.close(fig)

    return {
        "daily": daily_path,
        "hourly": hourly_path,
        "monthly": monthly_path,
    }


def build_report(
    frame: pd.DataFrame,
    plot_paths: dict[str, Path],
    hourly_rows: int,
    hourly_path: Path,
) -> Path:
    NOTE_DIR.mkdir(parents=True, exist_ok=True)
    report_path = NOTE_DIR / "EDA_REPORT.md"

    missing_count = int(frame.isna().sum().sum())
    zero_count = int((frame == 0).sum().sum())
    zero_share = zero_count / frame.size * 100
    values = frame.to_numpy()
    total_kwh = float(values.sum() / 4)

    duplicate_rows = int(frame.index.duplicated().sum())
    expected_interval = pd.Timedelta(minutes=15)
    gaps = frame.index.to_series().diff().dropna()
    interval_ok = bool((gaps == expected_interval).all())

    system_load = frame.sum(axis=1) / 4
    peak_timestamp = system_load.idxmax()
    peak_value = float(system_load.loc[peak_timestamp])

    customer_totals_kwh = frame.sum(axis=0) / 4
    top_customers = customer_totals_kwh.nlargest(10)

    top_rows = "\n".join(
        f"| {customer} | {value:,.2f} kWh |"
        for customer, value in top_customers.items()
    )

    report = f"""# Bao cao khai pha du lieu dien

Ngay tao: {datetime.now().strftime("%Y-%m-%d %H:%M")}

## Du lieu

- Tong so dong 15 phut: {len(frame):,}
- Tong so cot khach hang: {len(frame.columns):,}
- Moc bat dau: {frame.index.min()}
- Moc ket thuc: {frame.index.max()}
- Gia tri thieu: {missing_count:,}
- Gia tri bang 0: {zero_count:,} ({zero_share:.2f}% toan bo so do)
- Timestamp trung lap: {duplicate_rows:,}
- Chu ky trung binh 15 phut: {"Co" if interval_ok else "Khong"}
- Tong tiet thu tham chieu (kWh): {total_kwh:,.2f}
- Moc cong suat dinh cua toan bo he thong: {peak_timestamp} ({peak_value:,.2f} kWh trong 15 phut)

## Xu ly du lieu

Tep goc [LD2011_2014.txt](/N:/hoc_may/ML11-Electricity-Forecasting-main/ML11-Electricity-Forecasting/data/raw/LD2011_2014.txt) giam gia tri kW moi 15 phut.
Theo huong dan cua UCI, du lieu duoc chia cho 4 de quy doi sang kWh cho tung khoang 15 phut.
Tap du lieu theo gio duoc tao bang tong cac khoang 15 phut trong moi gio.

- Luong dong sau tong hop theo gio: {hourly_rows:,}
- Tep xu ly: [{hourly_path.name}](/N:/hoc_may/ML11-Electricity-Forecasting-main/ML11-Electricity-Forecasting/data/processed/{hourly_path.name})

## 10 khach hang co tong tieu thu cao nhat

| Khach hang | Tong tieu thu |
| --- | ---: |
{top_rows}

## Bieu do

![Tiet thu theo ngay](../outputs/{plot_paths["daily"].name})

![Ho so trung binh theo gio](../outputs/{plot_paths["hourly"].name})

![Tiet thu theo thang](../outputs/{plot_paths["monthly"].name})

## Ket luan ban dau

- Du lieu co du 370 cot khach hang va cac moc 15 phut lien tuc.
- Gia tri 0 chiem mot ty le lon vi mot so khach hang bat dau ghi du lieu sau nam 2011.
- Nen giu gia tri 0 cua du lieu goc trong giai doan chua co du lieu thay vi coi day la missing.
- Nen tach tap train/test theo thoi gian, khong shuffle du lieu.
- Can them dac trung lich: gio, ngay trong tuan, thang, quy, ngay le va lag.

## Lenh tai tao

```powershell
.\\.venv\\Scripts\\python.exe src/eda.py
```
"""

    report_path.write_text(report, encoding="utf-8")
    return report_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-file", type=Path, default=RAW_FILE)
    args = parser.parse_args()

    print(f"Reading: {args.raw_file}", flush=True)
    frame = load_data(args.raw_file)

    frame_kwh = frame / 4
    hourly = frame_kwh.resample("h").sum(min_count=1)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    hourly_path = PROCESSED_DIR / "electricity_hourly.parquet"
    hourly.to_parquet(hourly_path, index=True)

    plot_paths = save_plots(hourly)
    report_path = build_report(frame, plot_paths, len(hourly), hourly_path)

    print(f"Hourly rows: {len(hourly):,}", flush=True)
    print(f"Processed: {hourly_path}", flush=True)
    print(f"Report: {report_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
