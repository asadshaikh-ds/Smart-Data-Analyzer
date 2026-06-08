import numpy as np

def generate_insights(df):

    insights = []

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
    categorical_cols = df.select_dtypes(include=["object"]).columns

    # 1️⃣ Dataset Size Insight
    insights.append(
        f"The dataset contains {df.shape[0]} records across {df.shape[1]} features."
    )

    # 2️⃣ Missing Data Insight
    total_missing = df.isnull().sum().sum()
    if total_missing == 0:
        insights.append("The dataset contains no missing values, indicating strong structural integrity.")
    else:
        insights.append(f"The dataset contains {total_missing} missing values which may impact analysis.")

    # 3️⃣ Variance & Distribution Insight
    for col in numeric_cols:
        std_dev = df[col].std()
        mean_val = df[col].mean()

        if std_dev > mean_val * 0.5:
            insights.append(f"{col} shows high variability across records.")
        else:
            insights.append(f"{col} values are relatively consistent across records.")

    # 4️⃣ Correlation Insight
    if len(numeric_cols) > 1:
        corr_matrix = df[numeric_cols].corr()

        strong_corr = []

        for col1 in numeric_cols:
            for col2 in numeric_cols:
                if col1 != col2:
                    corr_value = corr_matrix.loc[col1, col2]
                    if abs(corr_value) > 0.7:
                        strong_corr.append((col1, col2, round(corr_value, 2)))

        if strong_corr:
            for item in strong_corr:
                insights.append(
                    f"There is a strong correlation ({item[2]}) between {item[0]} and {item[1]}."
                )
        else:
            insights.append("No strong correlations were detected among numerical variables.")

    # 5️⃣ Categorical Dominance Insight
    for col in categorical_cols:
        top_value = df[col].value_counts().idxmax()
        top_percent = round((df[col].value_counts().max() / len(df)) * 100, 2)

        if top_percent > 70:
            insights.append(
                f"{col} is heavily dominated by '{top_value}' ({top_percent}% of records)."
            )

    return insights
