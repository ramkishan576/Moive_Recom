from fastapi import FastAPI
import pickle
import pandas as pd

app = FastAPI()

# Load models
movies = pickle.load(open("../Movie_Recommendation_System/movies.pkl", "rb"))
similarity = pickle.load(open("../Movie_Recommendation_System/similarity.pkl", "rb"))


def recommend(movie):

    movie = movie.strip().lower()
    movies["title_lower"] = movies["title"].str.lower()

    matches = movies[movies["title_lower"] == movie]

    if matches.empty:
        return ["Movie not found"]

    index = matches.index[0]

    distances = similarity[index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


@app.get("/")
def home():
    return {"message": "Movie Recommendation API running"}


@app.get("/recommend/{movie}")
def get_recommendation(movie: str):

    recommendations = recommend(movie)

    return {"recommendations": recommendations}