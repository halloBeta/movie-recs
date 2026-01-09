from fastapi import FastAPI, HTTPException
from movie_app.data_loader import load_movies
from movie_app.recommender import MovieRecommender

app = FastAPI(title="Movie Recommendation Service")

movies_df = load_movies()
recommender = MovieRecommender(movies_df)

@app.get("/")
def health():
    return {"status": "running"}

@app.get("/recommend")
def recommend(movie: str, limit: int = 5):
    results = recommender.recommend(movie, limit)

    if not results:
        raise HTTPException(status_code=404, detail="Movie not found")

    return results
