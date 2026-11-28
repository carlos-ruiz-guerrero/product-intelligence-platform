import streamlit as st


st.set_page_config(
    page_title="Product Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

st.title(
    "📊 Product Intelligence Platform"
)

st.markdown(
    """
    Welcome to the Product
    Intelligence Platform.

    ### Available Modules

    ✅ Exploratory Data Analysis

    ✅ Product Clustering

    ✅ Product Classification

    🚧 Product Similarity Search

    🚧 Model Monitoring
    """
)

st.divider()

st.info(
    "Use the sidebar to navigate "
    "through the application."
)