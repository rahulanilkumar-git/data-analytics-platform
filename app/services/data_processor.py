from pathlib import Path

import pandas as pd


ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


def is_allowed_file(filename):
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


def load_dataframe(path):
    suffix = Path(path).suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    raise ValueError("Unsupported file type")


def profile_dataframe(df):
    numeric_columns = df.select_dtypes(include="number")
    missing_values = df.isna().sum().to_dict()

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "missing_values": {str(key): int(value) for key, value in missing_values.items()},
        "numeric_summary": numeric_columns.describe().fillna(0).to_dict(),
    }


def filter_dataframe(df, column=None, value=None, limit=100):
    if column and value is not None:
        if column not in df.columns:
            raise ValueError(f"Unknown column: {column}")
        df = df[df[column].astype(str) == str(value)]

    return df.head(limit).fillna("").to_dict(orient="records")
