from pathlib import Path
import sys

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from src.utils.search_engine import find_similar_products

st.title(
    "🔍 Product Similarity Search"
)

st.markdown(
    """
    Search for products that are
    similar to a given product title.
    """
)

query = st.text_input(
    "Enter product description",
    placeholder=
    "Apple iPhone 8 Plus 64GB"
)

top_n = st.slider(
    "Results",
    min_value=3,
    max_value=20,
    value=5
)

if st.button(
        "Search Similar Products"
):

    if query:

        results = find_similar_products(
            query,
            top_n
        )

        st.success(
            f"Top {top_n} matches found."
        )

        for i, (
                _,
                row
        ) in enumerate(
            results.iterrows(),
            start=1
        ):

            st.markdown(
                f"""
                ### {i}

                **Product**
                {row['Product Title']}

                **Category**
                {row['Category Label']}

                **Similarity**
                {row['similarity']:.2%}
                """
            )

            st.divider()

    else:

        st.warning(
            "Enter a product title."
        )
