import streamlit as st

from src.utils.product_matching import (
    compare_products
)

st.title("🔗 Product Matching")

st.markdown(
    """
    Compare two product titles and
    estimate how similar they are.
    """
)

product_a = st.text_area(
    "Product A",
    placeholder=
    "Apple iPhone 8 Plus 64GB Silver"
)

product_b = st.text_area(
    "Product B",
    placeholder=
    "Apple iPhone 8 Plus 64 GB Space Gray"
)

if st.button(
        "Compare Products",
        use_container_width=True
):

    if product_a.strip() and product_b.strip():

        similarity = compare_products(
            product_a,
            product_b
        )

        st.subheader(
            "Similarity Score"
        )

        st.metric(
            "Similarity",
            f"{similarity:.2%}"
        )

        st.progress(
            float(similarity)
        )

        if similarity >= 0.90:

            st.success(
                "✅ Very likely the same product."
            )

        elif similarity >= 0.70:

            st.info(
                "⚠️ Potential match."
            )

        else:

            st.warning(
                "❌ Likely different products."
            )

    else:

        st.warning(
            "Please enter both product descriptions."
        )

st.divider()

st.subheader(
    "Example Tests"
)

st.code(
    """Apple iPhone 8 Plus 64GB Silver"""
)

st.code(
    """Apple iPhone 8 Plus 64 GB Silver"""
)