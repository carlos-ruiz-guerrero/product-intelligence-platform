import streamlit as st

st.set_page_config(
    page_title="Product Intelligence Platform",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Product Intelligence Platform")

st.caption(
        "Machine Learning Platform"
    )

st.markdown(
    """
    Machine Learning and NLP platform for:

    - Product Classification
    - Product Clustering
    - Product Similarity Search
    - Product Analytics
    - Model Monitoring
    """
)

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Products", "35,311")

with col2:
    st.metric("Categories", "10")

with col3:
    st.metric("Merchants", "306")

with col4:
    st.metric("Clusters", "13,233")

st.divider()

st.info(
    "Use the navigation menu on the left to explore the platform."
)