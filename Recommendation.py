import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = {
    "title": [
        "Inception","The Dark Knight","Interstellar","Avengers Endgame",
        "Titanic","The Notebook","La La Land","Joker",
        "The Hangover","Deadpool","John Wick","The Conjuring",
        "A Quiet Place","Mission Impossible Fallout","Spider Man No Way Home"
    ],

    "genre": [
        "sci-fi thriller","action crime","sci-fi drama","action superhero",
        "romance drama","romance drama","romance musical","crime drama",
        "comedy","action comedy","action thriller","horror thriller",
        "horror sci-fi","action spy","action superhero"
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(df["genre"])

def recommend_by_genre(user_genre):
    user_vector = vectorizer.transform([user_genre.lower()])
    similarity = cosine_similarity(user_vector, tfidf_matrix)

    scores = list(enumerate(similarity[0]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\nTop 5 Recommended Hollywood Movies:\n")

    for i in scores[:5]:
        print(df.iloc[i[0]]["title"])

try:
    genre_input = input("Enter a genre (action/romance/comedy/horror/sci-fi): ")
    recommend_by_genre(genre_input)
except KeyboardInterrupt:
    print("\nProgram stopped by user.")