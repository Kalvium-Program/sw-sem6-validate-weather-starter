"""Check a daily weather file: stop on a broken file, hold back bad rows."""
import sys

import pandas as pd

REQUIRED = ["STATION", "DATE", "PRCP"]


class FileRejected(Exception):
    """The whole file is unusable. Nothing from it may be published."""


def check_columns(df):
    missing = [col for col in REQUIRED if col not in df.columns]
    if missing:
        raise FileRejected(f"missing required column(s): {', '.join(missing)}")


def problem_with(row):
    if not row["STATION"].strip():
        return "STATION is blank"
    if pd.isna(pd.to_datetime(row["DATE"], format="%Y-%m-%d", errors="coerce")):
        return f"DATE is not a real date: {row['DATE']!r}"
    rain = pd.to_numeric(row["PRCP"], errors="coerce")
    if pd.isna(rain):
        return f"PRCP is not a number: {row['PRCP']!r}"
    if rain < 0:
        return f"PRCP is negative: {rain}"
    return None


def validate(path):
    try:
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
    except pd.errors.EmptyDataError as err:
        raise FileRejected("empty CSV (no header)") from err
    except pd.errors.ParserError as err:
        raise FileRejected(f"malformed CSV: {err}") from err
    check_columns(df)
    if df.empty:
        raise FileRejected("CSV has a header but no data rows")

    df["source_file"] = path
    df["source_line"] = df.index + 2          # line 1 is the header
    df["reason"] = df.apply(problem_with, axis=1)

    accepted = df[df["reason"].isna()].drop(columns="reason")
    quarantined = df[df["reason"].notna()]
    return df, accepted, quarantined


if __name__ == "__main__":
    path = sys.argv[1]
    try:
        df, accepted, quarantined = validate(path)
    except FileRejected as err:
        print(f"REJECTED {path}: {err}")
        print("Nothing was published.")
        sys.exit(1)

    if len(df) != len(accepted) + len(quarantined):
        raise RuntimeError("counts do not reconcile")
    accepted.to_csv("output/accepted.csv", index=False)
    quarantined.to_csv("output/quarantine.csv", index=False)
    print(quarantined[["source_line", "DATE", "PRCP", "reason"]].to_string(index=False))
    print()
    print(f"Input rows: {len(df)}  Accepted: {len(accepted)}  Quarantined: {len(quarantined)}")
