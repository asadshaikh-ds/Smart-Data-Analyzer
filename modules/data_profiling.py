import pandas as pd

def profile_data(df):
    profile = {}

    profile["shape"] = df.shape

    profile["column_types"] = df.dtypes.astype(str).to_dict()

    profile["missing_percent"] = (
        (df.isnull().sum() / len(df)) * 100
    ).round(2).to_dict()

    profile["unique_counts"] = df.nunique().to_dict()

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    if len(numeric_cols) > 0:
        profile["correlation"] = df[numeric_cols].corr().round(2).to_dict()
    else:
        profile["correlation"] = {}

    return profile
