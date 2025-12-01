import pickle
import streamlit as st

def recommend(movie):
    index = movies[movies['Series_Title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    names = []
    posters = []

    for i in distances[1:6]:
        names.append(movies.iloc[i[0]].Series_Title)
        posters.append(movies.iloc[i[0]].Poster_Link)

    return names, posters


st.header("Movie Recommender System")

movies = pickle.load(open("movie_list.pkl", "rb"))
similarity = pickle.load(open("sims.pkl", "rb"))

movie_list = movies["Series_Title"].values
selected_movie = st.selectbox("Select a movie", movie_list)


#persist recommendation display
if "show_recs" not in st.session_state:
    st.session_state.show_recs = False

if st.button("Show Recommendation"):
    st.session_state.show_recs = True


#Display recommendations outside the button block
if st.session_state.show_recs:

    names, posters = recommend(selected_movie)
    cols = st.columns(5)

    st.session_state["recommended_movie_names"] = names
    st.session_state["recommended_poster_links"] = posters
    st.session_state["similar_movies_df"] = movies[movies['Series_Title'].isin(names)]

    for i, col in enumerate(cols):
        with col:
            st.image(posters[i], width=200)

            #store a *single row* instead of a DataFrame slice
            if st.button(names[i], key=f"rec_btn_{i}"):
                st.session_state["movie"] = movies[movies['Series_Title'] == names[i]]
                st.session_state["poster"] = posters[i]
                st.switch_page("pages/details.py")


