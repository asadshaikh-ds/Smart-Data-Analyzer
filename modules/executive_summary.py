def generate_executive_summary(
    df,
    quality_score,
    raw_validation,
    cleaned_validation,
    cleaning_log
):

    total_rows = df.shape[0]
    total_columns = df.shape[1]

    # Raw issues
    raw_missing = raw_validation.get("total_missing", 0)
    raw_duplicates = raw_validation.get("duplicate_rows", 0)

    # Cleaning actions
    duplicates_removed = cleaning_log.get("duplicates_removed", 0)
    missing_fixed = cleaning_log.get("missing_filled", 0)
    gender_fixed = cleaning_log.get("invalid_gender_fixed", 0)

    summary = f"""
    The dataset contains {total_rows} records and {total_columns} features.

    Initial analysis detected {raw_missing} missing values and {raw_duplicates} duplicate rows.

    During data cleaning:
    - {duplicates_removed} duplicate rows were removed.
    - {missing_fixed} missing values were filled.
    - {gender_fixed} invalid gender entries were corrected.

    Final data quality score is {quality_score}/100.
    """

    return summary.strip()
