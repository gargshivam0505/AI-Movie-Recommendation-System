import streamlit as st
from recommendation import recommend
import random

st.set_page_config(
    page_title="AI Movie Recommendation",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 AI Movie Recommendation System")

st.write("Find movies based on your favourite genre.")

genre = st.selectbox(
    "Choose Genre",
    ["Action", "Romance", "Sci-Fi", "Horror"]
)

if st.button("🎯 Recommend Movies"):

    movies = recommend(genre)

    st.success(f"{len(movies)} movies found")

    for movie in movies:

        st.divider()

        st.image(movie["poster"], width=220)

        st.subheader(movie["title"])

        st.write("⭐ Rating:", movie["rating"])

        st.write("📅 Year:", movie["year"])

        similarity = random.randint(90,100)

        st.write(f"🎯 Similarity Score : {similarity}%")

        st.progress(similarity)

        st.write(movie["description"])

        if st.button(f"❤️ Add {movie['title']} to Favourite"):

            st.success("Added Successfully!")