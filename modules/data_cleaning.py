import pandas as pd
import numpy as np

def clean_data(df):

    df = df.copy()

    cleaning_log = {
        "duplicates_removed": 0,
        "missing_filled": 0,
        "invalid_gender_fixed": 0,
        "text_cleaned": 0
    }

    # -------------------------------------------------
    # 1️⃣ Standardize column names
    # -------------------------------------------------
    df.columns = df.columns.str.strip()

    # -------------------------------------------------
    # 2️⃣ Replace empty strings with NaN
    # -------------------------------------------------
    df.replace("", np.nan, inplace=True)

    # -------------------------------------------------
    # 3️⃣ Remove duplicates
    # -------------------------------------------------
    before_dup = len(df)
    df = df.drop_duplicates()
    cleaning_log["duplicates_removed"] = before_dup - len(df)

    # -------------------------------------------------
    # 4️⃣ Count missing BEFORE filling
    # -------------------------------------------------
    total_missing_before = df.isnull().sum().sum()

    # -------------------------------------------------
    # 5️⃣ Fix text encoding issues (optional safety)
    # -------------------------------------------------
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip()
        cleaning_log["text_cleaned"] += len(df)

    # -------------------------------------------------
    # 6️⃣ Handle numeric columns
    # -------------------------------------------------
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].mean())

    # -------------------------------------------------
    # 7️⃣ Handle categorical columns
    # -------------------------------------------------
    categorical_cols = df.select_dtypes(include=["object"]).columns

    for col in categorical_cols:
        if df[col].isnull().sum() > 0:
            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])
            else:
                df[col] = df[col].fillna("Unknown")

    # -------------------------------------------------
    # 8️⃣ Fix invalid gender values safely
    # -------------------------------------------------
    if "Gender" in df.columns:

        valid_genders = ["Male", "Female"]

        for i in df.index:
            gender_value = df.at[i, "Gender"]

            if gender_value not in valid_genders:
                df['Gender'] = df['Gender'].fillna(df['Gender'].mode())
    # -------------------------------------------------
    # 9️⃣ Count missing AFTER filling
    # -------------------------------------------------
    total_missing_after = df.isnull().sum().sum()
    cleaning_log["missing_filled"] = int(total_missing_before - total_missing_after)

    return df, cleaning_log
