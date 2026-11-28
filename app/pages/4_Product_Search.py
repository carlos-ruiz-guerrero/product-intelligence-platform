import streamlit as st

from sklearn.metrics.pairwise import (
    cosine_similarity
)

from src.data.loader import (
    load_data
)

from src.features.tfidf_features import (
    create_tfidf_features
)

st.title(
    "🔍 Product Similarity Search"
)

st.markdown(
    """
    Search for products that are
    similar to a given product title.
    """
)

df = load_data()

X, vectorizer = create_tfidf_features(
    df["clean_title"]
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

        query_vector = (
            vectorizer.transform(
                [query]
            )
        )

        similarities = (
            cosine_similarity(
                query_vector,
                X
            )
            .flatten()
        )

        results = (
            df.copy()
        )

        results[
            "similarity"
        ] = similarities

        results = (
            results
            .sort_values(
                "similarity",
                ascending=False
            )
            .head(top_n)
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
