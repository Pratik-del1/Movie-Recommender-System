import streamlit as st
import pickle
import pandas as pd

st.set_page_config(layout="wide")
st.title("🎬 Movie Details")

# Retrieve passed data
movie = st.session_state.get("movie", None)
poster = st.session_state.get("poster", None)

if movie is None:
    st.error("No movie selected. Please go back.")
    if st.button("⬅ Back to Home"):
        st.switch_page("app.py")   # change if your main file name differs
    st.stop()

# Convert to normal row
movie = movie.iloc[0]

# Load dataset for similar movies
movies = pickle.load(open("movie_list.pkl", "rb"))
similarity = pickle.load(open("sims.pkl", "rb"))

def recommend(movie_name):
    index = movies[movies['Series_Title'] == movie_name].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    names = []
    posters = []

    for i in distances[1:6]:
        names.append(movies.iloc[i[0]].Series_Title)
        posters.append(movies.iloc[i[0]].Poster_Link)

    return names, posters

# Layout Section
col1, col2 = st.columns([1, 2])

with col1:
    st.image(poster, width=300)

with col2:
    st.markdown(
        f"""
        <h1>{movie['Series_Title']}</h1>
        <h3 style='color:gray'>({movie['year']})</h3>
        <h2 style='font-size:22px'>Director: {movie['director']}</h2>
        <h3 style='font-size:20px'>Genre: {movie['genre']}</h3>
        """, unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <p style="font-size:20px;">
            ⭐ <strong>Rating:</strong> {movie["rating"]}
        </p>
        """,
        unsafe_allow_html=True
    )

# Overview
st.subheader("📘 Overview")
st.write(movie["overview"])

# Cast
st.subheader("🎭 Cast")
st.write(movie["cast"])



#SIMILAR MOVIES CAROUSEL
st.subheader("🎞️ Similar Movies")

names, posters = recommend(movie["Series_Title"])

# Outer container
scroll_area = st.container()

# Create horizontal columns dynamically
cols = scroll_area.columns(len(names), gap="large")

for i, col in enumerate(cols):
    with col:
        st.image(posters[i], width=150)
        st.markdown(f"**{names[i]}**")

        if st.button("View", key=f"sim_{i}"):
            st.session_state["movie"] = movies[movies["Series_Title"] == names[i]]
            st.session_state["poster"] = posters[i]
            st.switch_page("pages/details.py")

# Back Button
if st.button("⬅ Back to Home"):
    st.switch_page("Movie_Recommender.py")   # rename to your main file name
