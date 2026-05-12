import streamlit as st
import requests
import pickle

# Page title
st.title("🎬 Movie Recommendation System")

# Load movie list for dropdown
movies = pickle.load(open("../Movie_Recommendation_System/movies.pkl", "rb"))

movie_list = movies["title"].values

# Dropdown selection
selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

# Recommend button
if st.button("Recommend"):

    url = f"http://127.0.0.1:8000/recommend/{selected_movie}"

    response = requests.get(url)

    data = response.json()

    st.subheader("Recommended Movies:")

    for movie in data["recommendations"]:
        st.write(movie)