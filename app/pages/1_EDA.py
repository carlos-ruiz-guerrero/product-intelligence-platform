from pathlib import Path
import sys

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Libraries
import streamlit as st
import plotly.express as px

# Project modules
from src.data.loader import load_data

st.title("📊 Exploratory Data Analysis")

df = load_data()

# =====================================================
# KPI SECTION
# =====================================================

st.subheader("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Products",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Categories",
        df["Category Label"].nunique()
    )

with col3:
    st.metric(
        "Merchants",
        df["Merchant ID"].nunique()
    )

with col4:
    st.metric(
        "Clusters",
        df["Cluster ID"].nunique()
    )

st.divider()

# =====================================================
# CATEGORY DISTRIBUTION
# =====================================================

st.subheader(
    "Products Per Category"
)

category_counts = (
    df["Category Label"]
    .value_counts()
    .reset_index()
)

category_counts.columns = [
    "Category",
    "Count"
]

fig = px.bar(
    category_counts,
    x="Category",
    y="Count",
    color="Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# PRODUCT TITLE LENGTH
# =====================================================

st.subheader(
    "Product Title Length Distribution"
)

df["title_length"] = (
    df["Product Title"]
    .str.len()
)

fig = px.histogram(
    df,
    x="title_length",
    nbins=50
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# CLUSTER SIZE DISTRIBUTION
# =====================================================

cluster_sizes = (
    df.groupby(
        "Cluster ID"
    )
    .size()
    .reset_index(
        name="Products"
    )
)

st.subheader(
    "Cluster Size Distribution"
)

fig = px.histogram(
    cluster_sizes,
    x="Products",
    nbins=30
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# SAMPLE DATA
# =====================================================

st.subheader(
    "Dataset Sample"
)

st.dataframe(
    df.head(20),
    use_container_width=True
)