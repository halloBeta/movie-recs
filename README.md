# Movie Recommendation Service
- A simple movie recommendation service built using python and fastAPI.
- This project demonstrates a content based recommendation system using movie genres and TF-IDF vectorization.
- Dataset comes from a csv file

## Local setup in Windows
- python -m venv venv
- venv\scripts\activate
- uvicorn movie_app.main:app --reload