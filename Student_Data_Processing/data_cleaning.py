import pandas as pd
import numpy as np
def missing_report(df):
    """Count missing values."""
    return df.isna().sum()
def clean_data(df, num_strategy="median",
               text_strategy="Unknown"):
    """Clean duplicates, missing and invalid values."""

    df = df.copy()
    before = len(df)
    missing_before = missing_report(df)

    id_col = "student_id" if "student_id" in df else "order_id"

    exact_duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    conflicts = df[df.duplicated(id_col, keep=False)]
    df = df.drop_duplicates(subset=id_col)

    duplicates_removed = before - len(df)

    numeric_columns = [
        c for c in (
            "maths", "science", "english",
            "attendance_pct", "quantity", "unit_price"
        ) if c in df.columns
    ]

    invalid_count = 0
    numeric_filled = 0

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

        if col in ("maths", "science", "english",
                   "attendance_pct"):
            invalid = (df[col] < 0) | (df[col] > 100)
        else:
            invalid = df[col] < 0

        invalid_count += invalid.sum()
        df.loc[invalid, col] = np.nan

        numeric_filled += df[col].isna().sum()

        if num_strategy == "mean":
            value = df[col].mean()
        elif num_strategy == "median":
            value = df[col].median()
        elif num_strategy == "zero":
            value = 0
        else:
            raise ValueError("Invalid numeric strategy")

        df[col] = df[col].fillna(
            0 if pd.isna(value) else value
        )

    text_cols = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for col in text_cols:
        df[col] = df[col].str.strip()
        df[col] = df[col].replace("", np.nan)

        if col in ("department", "gender"):
            df[col] = df[col].str.upper()
        elif col != "order_date":
            df[col] = df[col].str.title()

    text_missing = df[text_cols].isna().sum().sum()

    if text_strategy == "drop":
        df = df.dropna(subset=text_cols)
    else:
        df[text_cols] = df[text_cols].fillna("Unknown")

    summary = {
        "Rows before": before,
        "Exact duplicates": exact_duplicates,
        "Duplicates removed": duplicates_removed,
        "Missing before": missing_before.to_dict(),
        "Invalid values": invalid_count,
        "Numeric values filled": numeric_filled,
        "Numeric strategy": num_strategy,
        "Text missing": text_missing,
        "Text strategy": text_strategy,
        "Rows after": len(df),
        "Conflicting IDs": conflicts.to_string(index=False)
    }

    print("\n--- CLEANING SUMMARY ---")

    for key, value in summary.items():
        print(key, ":", value)

    return df.reset_index(drop=True), summary