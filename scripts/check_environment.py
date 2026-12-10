"""Kiểm thử môi trường tuần 1 với dữ liệu tổng hợp."""

import argparse
import sys
from io import BytesIO

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import torch
from scipy.stats import describe
from sklearn.metrics import mean_absolute_error
from statsmodels.tsa.stattools import acf


def check_data_and_plot():
    hours = pd.date_range("2025-01-01", periods=48, freq="h")
    load = pd.Series(np.arange(48, dtype=float), index=hours, name="load")
    parquet = BytesIO()
    load.to_frame().to_parquet(parquet, engine="pyarrow")
    parquet.seek(0)
    restored = pd.read_parquet(parquet, engine="pyarrow")["load"]
    pd.testing.assert_series_equal(load, restored, check_freq=False)
    np.testing.assert_allclose(load.resample("D").mean(), [11.5, 35.5])
    np.testing.assert_allclose(describe(load).mean, 23.5)
    np.testing.assert_allclose(mean_absolute_error(load.iloc[1:], load.iloc[:-1]), 1)
    np.testing.assert_allclose(acf(load, nlags=1, fft=False), [1, 0.9375])

    fig, ax = plt.subplots()
    sns.lineplot(x=hours, y=load.to_numpy(), ax=ax)
    png = BytesIO()
    fig.savefig(png, format="png")
    plt.close(fig)
    if not png.getvalue().startswith(b"\x89PNG\r\n\x1a\n"):
        raise RuntimeError("Matplotlib failed to render a PNG")
    print("OK | pandas, PyArrow, SciPy, scikit-learn, statsmodels, seaborn, Matplotlib")


def check_tensor(device):
    if device == "cuda":
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA requested but unavailable")
        gpu = torch.cuda.get_device_properties(0)
        print(f"GPU | {gpu.name} | {gpu.total_memory / 2**30:.1f} GiB | CUDA {torch.version.cuda}")

    left = (np.arange(256 * 128) % 7).astype(np.float32).reshape(256, 128)
    right = (np.arange(128 * 64) % 5).astype(np.float32).reshape(128, 64)
    result = torch.from_numpy(left).to(device) @ torch.from_numpy(right).to(device)
    if result.device.type != device:
        raise RuntimeError(f"Unexpected result device: {result.device}")
    if device == "cuda":
        torch.cuda.synchronize()
    actual = result.cpu().numpy()
    np.testing.assert_array_equal(actual, left @ right)
    print(f"OK | torch {torch.__version__} | {device} | 256x128 @ 128x64 | sum={actual.sum():.0f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    args = parser.parse_args()
    if sys.version_info[:2] != (3, 11):
        raise RuntimeError(f"ML11 requires Python 3.11, found {sys.version.split()[0]}")
    print(f"Python {sys.version.split()[0]} | {sys.executable}")
    check_data_and_plot()
    check_tensor(args.device)
