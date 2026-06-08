def validate_data(df):

    results = {}

    # -------------------------------------------------
    # 1️⃣ Basic Structure
    # -------------------------------------------------
    results["shape"] = df.shape
    results["total_rows"] = df.shape[0]
    results["total_columns"] = df.shape[1]

    # -------------------------------------------------
    # 2️⃣ Duplicate Rows
    # -------------------------------------------------
    results["duplicate_rows"] = int(df.duplicated().sum())

    # -------------------------------------------------
    # 3️⃣ Missing Values
    # -------------------------------------------------
    total_missing = int(df.isnull().sum().sum())
    results["total_missing"] = total_missing

    total_cells = df.shape[0] * df.shape[1]

    if total_cells > 0:
        results["missing_percent"] = round(
            (total_missing / total_cells) * 100,
            2
        )
    else:
        results["missing_percent"] = 0

    # -------------------------------------------------
    # 4️⃣ Column-wise Missing Report
    # -------------------------------------------------
    results["missing_by_column"] = (
        df.isnull()
        .sum()
        .to_dict()
    )

    # -------------------------------------------------
    # 5️⃣ Negative Numeric Values
    # -------------------------------------------------
    negative_columns = []

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    for col in numeric_cols:
        if (df[col] < 0).any():
            negative_columns.append(col)

    results["negative_value_columns"] = negative_columns

    # -------------------------------------------------
    # 6️⃣ Gender Validation (if exists)
    # -------------------------------------------------
    invalid_gender_rows = 0

    if "Gender" in df.columns:
        valid_genders = ["Male", "Female"]

        for value in df["Gender"]:
            if value not in valid_genders:
                invalid_gender_rows += 1

    results["invalid_gender_count"] = invalid_gender_rows

    return results
