from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim
model = SentenceTransformer("all-MiniLM-L6-v2")

text = "I love Artificial Inntelligence and Data Science"
embedding = model.encode(text)
# print(type(embedding))
# print(len(embedding)).

movies = [
    "Astronauts travel through a wormhole.",
    "A tragic love story aboard the Titanic.",
    "Batman battles the Joker."
]

movie_embedding = model.encode(movies)

# print(len(movie_embedding))
# print(movie_embedding[0])

print(
    cos_sim(
        movie_embedding[0].reshape(1,-1),
        movie_embedding[1].reshape(1,-1)
    )
)

print("Successfull")