from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, df):
        self.df = df
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(
            df["combined_features"]
        )

    def recommend(self, title, top_n=5):
        if title not in self.df["title"].values:
            return []

        idx = self.df[self.df["title"] == title].index[0]

        similarity_scores = cosine_similarity(
            self.tfidf_matrix[idx], self.tfidf_matrix
        )[0]

        similar_indices = similarity_scores.argsort()[::-1][1:top_n + 1]

        return self.df.iloc[similar_indices][["title", "genres"]].to_dict(
            orient="records"
        )
