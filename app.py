
import streamlit as st
import pandas as pd
from recommender import recommend

# Page configuration
st.set_page_config(
    page_title="Netflix Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #141414;
    color: red;
}

h2, h3, p, label {
    color: white !important;
}

h1{
    color: red !important;
}

.stTextInput input {
    background-color: #292929;
    color: white;
}

.stButton button {
    background-color: #E50914;
    color: white;
    border: none;
    border-radius: 5px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #b20710;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Application heading
st.title("🎬 NETFLIX RECOMMENDATION SYSTEM")

st.subheader(
    "Discover movies and TV shows similar to your favourites."
)

st.divider()

# Search section
st.subheader("Find Your Next Favourite")

movie_name = st.text_input(
    "Enter a movie or TV show name",
    placeholder="Example: Stranger Things"
)

if st.button("Get Recommendations"):

    if movie_name.strip():

        results = recommend(movie_name, top_n=10)

        if not results.empty:
            st.subheader("Your Recommendations")
            st.subheader("Recommended For You")
            cols = st.columns(3)
            for index, row in results.iterrows():
                with cols[index % 3]:
                    st.markdown(f"""
                    <div style="
                    background-color: #242424;
                    padding: 15px;
                    border-radius: 10px;
                    margin-bottom: 15px;
                    min-height:250px;
                    max-height: 250px;
                    border: 1px solid #383838;
                ">
                <h3 style="color: #E50914;">
                    {row['title']}
                </h3>
                <p style="color: white;">
                    <b>Type:</b> {row['type']}
                </p>
                <p style="color: white;">
                    <b>Genre:</b> {row['genre']}
                </p>
                <p style="color: #46d369;">
                    <b>Similarity:</b>
                    {row['similarity_score']}%
                </p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning(
                "Title not found. Please check the spelling."
            )
    else:
        st.warning("Please enter a movie or TV show name.")
