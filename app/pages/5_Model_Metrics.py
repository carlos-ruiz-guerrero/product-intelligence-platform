from pathlib import Path
import sys

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px

from src.config import METRICS_DIR

# =====================================================
# LOAD METRICS
# =====================================================

metrics = pd.read_csv(
    METRICS_DIR /
    "classification_metrics.csv"
)

accuracy = metrics.loc[
    0,
    "accuracy"
]

precision = metrics.loc[
    0,
    "precision"
]

recall = metrics.loc[
    0,
    "recall"
]

f1 = metrics.loc[
    0,
    "f1"
]

# =====================================================
# PAGE TITLE
# =====================================================

st.title("📈 Model Metrics")

st.subheader(
    "Classification Performance"
)

# =====================================================
# KPI CARDS
# =====================================================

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

# =====================================================
# METRICS BAR CHART
# =====================================================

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

# =====================================================
# CONFUSION MATRIX
# =====================================================

st.subheader(
    "Confusion Matrix"
)

cm = pd.read_csv(
    METRICS_DIR /
    "confusion_matrix.csv"
)

fig_cm = px.imshow(
    cm,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Blues"
)

fig_cm.update_layout(
    height=700
)

st.plotly_chart(
    fig_cm,
    use_container_width=True
)

# =====================================================
# MODEL INFORMATION
# =====================================================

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