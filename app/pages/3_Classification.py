from pathlib import Path
import sys

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from src.classification.predict import predict_category


st.title("🤖 Product Category Classification")

st.markdown(
    """
    Predict the category of a product
    using a Machine Learning model
    trained on the Product
    Classification and Clustering dataset.
    """
)

st.divider()

product_title = st.text_area(
    "Product Title",
    height=120,
    placeholder=(
        "Example:\n"
        "Apple iPhone 14 Pro Max 256GB"
    )
)


if st.button(
        "Predict Category",
        use_container_width=True
):

    if product_title.strip():

        result = predict_category(
            product_title
        )

        category = result["category"]

        confidence = (
            result["confidence"]
        )

        st.success(
            "Prediction completed successfully."
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                label="Category",
                value=category
            )

        with col2:

            st.metric(
                label="Confidence",
                value=f"{confidence:.2%}"
            )

        st.progress(confidence)

    else:

        st.warning(
            "Please enter a product title."
        )


st.divider()

st.subheader(
    "Try these examples"
)

examples = [
    "Apple iPhone 14 Pro Max",
    "Intel Core i9 14900K",
    "Bosch SMS4 Dishwasher",
    "Samsung 65 Inch OLED TV",
    "Canon EOS R6 Camera"
]

for example in examples:

    st.code(example)