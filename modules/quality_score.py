def calculate_quality_score(df, validation_results):

    score = 100

    # -------------------------------------------------
    # Deduct for missing data
    # -------------------------------------------------
    missing_percent = validation_results.get("missing_percent", 0)

    score -= missing_percent * 0.5  # penalty weight

    # -------------------------------------------------
    # Deduct for duplicate rows
    # -------------------------------------------------
    duplicate_rows = validation_results.get("duplicate_rows", 0)
    score -= duplicate_rows * 2

    # -------------------------------------------------
    # Deduct for negative values
    # -------------------------------------------------
    negative_columns = validation_results.get("negative_value_columns", [])
    score -= len(negative_columns) * 5

    # -------------------------------------------------
    # Deduct for invalid gender entries
    # -------------------------------------------------
    invalid_gender = validation_results.get("invalid_gender_count", 0)
    score -= invalid_gender * 2

    # -------------------------------------------------
    # Ensure score stays between 0 and 100
    # -------------------------------------------------
    score = max(0, min(100, round(score, 2)))

    return score