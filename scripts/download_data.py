"""Download and validate the original UCI electricity load data."""

import csv
from datetime import datetime, timedelta
from math import isfinite
from pathlib import Path
import shutil
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile


SOURCE_URL = "https://archive.ics.uci.edu/static/public/321/electricityloaddiagrams20112014.zip"
DATA_NAME = "LD2011_2014.txt"
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
CLIENTS = [f"MT_{i:03d}" for i in range(1, 371)]
FIRST = datetime(2011, 1, 1, 0, 15)
LAST = datetime(2015, 1, 1)
INTERVAL = timedelta(minutes=15)
EXPECTED_ROWS = (LAST - FIRST) // INTERVAL + 1


def validate(path):
    """Stream one CSV record at a time and validate every field."""
    with path.open(encoding="utf-8-sig", newline="") as file:
        records = csv.reader(file, delimiter=";", strict=True)
        header = next(records, None)
        if header != ["", *CLIENTS]:
            raise ValueError("Unexpected header. Expected an empty name followed by MT_001 to MT_370.")

        expected_time = FIRST
        rows = 0
        for line, row in enumerate(records, start=2):
            if len(row) != len(header):
                raise ValueError(f"Line {line}: expected {len(header)} columns, got {len(row)}.")
            if row[0] != expected_time.isoformat(sep=" "):
                raise ValueError(f"Line {line}: expected timestamp {expected_time}, got {row[0]!r}.")
            try:
                for value in row[1:]:
                    # The UCI file uses a decimal comma.
                    number = float(value.replace(",", "."))
                    if not isfinite(number):
                        raise ValueError(f"non-finite value {value!r}")
            except ValueError as error:
                raise ValueError(f"Line {line}: invalid load value ({error}).") from error
            rows += 1
            expected_time += INTERVAL

    if rows != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS} data rows, got {rows}.")
    return rows, header


def download_and_validate(destination):
    # Keep incomplete downloads and extractions off the final path.
    with TemporaryDirectory(prefix=".uci-", dir=destination.parent) as directory:
        temporary = Path(directory)
        archive = temporary / "dataset.zip"
        print(f"Downloading from {SOURCE_URL}", flush=True)
        with urlopen(SOURCE_URL, timeout=60) as response, archive.open("wb") as file:
            shutil.copyfileobj(response, file, length=1024 * 1024)
        print(f"Extracting {DATA_NAME} and validating all records...", flush=True)
        # Stage beside the final file so it inherits data/raw permissions on Windows.
        with NamedTemporaryFile(dir=destination.parent, prefix=".uci-", suffix=".txt", delete=False) as file:
            extracted = Path(file.name)
        try:
            with ZipFile(archive) as package, package.open(DATA_NAME) as source, extracted.open("wb") as file:
                shutil.copyfileobj(source, file, length=1024 * 1024)
            result = validate(extracted)
            # On Windows, rename fails if a concurrent run already installed the file.
            if destination.exists():
                return validate(destination)
            extracted.rename(destination)
            return result
        finally:
            extracted.unlink(missing_ok=True)


def main():
    destination = RAW_DIR / DATA_NAME
    try:
        if destination.exists():
            print(f"Validating existing file without downloading: {destination}", flush=True)
            rows, header = validate(destination)
        else:
            RAW_DIR.mkdir(parents=True, exist_ok=True)
            rows, header = download_and_validate(destination)
    except (OSError, BadZipFile, KeyError, ValueError, csv.Error) as error:
        print(f"Validation or download failed: {error}", file=sys.stderr)
        return 1

    print(f"File: {destination} ({destination.stat().st_size:,} bytes)")
    print(f"Data rows: {rows:,} | Columns: {len(header)}")
    print(f"Timestamp: {header[0]!r} (unnamed), YYYY-MM-DD HH:MM:SS")
    print(f"Load columns: {header[1]} to {header[-1]} (consecutive), finite float values in kW")
    print(f"Time range: {FIRST} to {LAST} | Interval: {INTERVAL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
