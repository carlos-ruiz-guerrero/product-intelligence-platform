import streamlit as st
import plotly.express as px
import pandas as pd

st.title("📈 Model Metrics")

st.subheader(
    "Classification Performance"
)

accuracy = 0.9537
precision = 0.9540
recall = 0.9537
f1 = 0.9536

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Accuracy",
        f"{accuracy:.2%}"
    )

    st.metric(
        "Precision",
        f"{precision:.2%}"
    )

with col2:
    st.metric(
        "Recall",
        f"{recall:.2%}"
    )

    st.metric(
        "F1 Score",
        f"{f1:.2%}"
    )

st.divider()

st.subheader(
    "Model Comparison"
)

metrics_df = pd.DataFrame(
    {
        "Metric": [
            "Accuracy",
            "Precision",
            "Recall",
            "F1"
        ],
        "Score": [
            accuracy,
            precision,
            recall,
            f1
        ]
    }
)

fig = px.bar(
    metrics_df,
    x="Metric",
    y="Score",
    text="Score",
    color="Metric"
)

fig.update_traces(
    texttemplate="%{y:.2%}",
    textposition="outside"
)

fig.update_layout(
    yaxis_range=[0, 1]
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader(
    "Current Models"
)

st.markdown(
    """
    ### Classification

    ✅ Logistic Regression

    ### Clustering

    ✅ K-Means

    ### Future Models

    - Random Forest
    - XGBoost
    - HDBSCAN
    - Sentence Transformers
    """
)