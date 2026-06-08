import plotly.express as px
import plotly.graph_objects as go

def generate_eda(df):
    results = {}
    charts = []

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    for col in numeric_cols[:2]:
        fig = px.histogram(
            df,
            x=col,
            template="simple_white",
            color_discrete_sequence=["#2563eb"]
        )
        charts.append(fig.to_html(full_html=False))

    if len(numeric_cols) > 1:
        corr = df[numeric_cols].corr()

        heatmap = go.Figure(
            data=go.Heatmap(
                z=corr.values,
                x=corr.columns,
                y=corr.columns,
                colorscale="Blues"
            )
        )

        heatmap.update_layout(template="simple_white")
        charts.append(heatmap.to_html(full_html=False))

    results["charts"] = charts
    return results
