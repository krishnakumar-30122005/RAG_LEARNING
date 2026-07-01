from transformers import DiaTokenizer
import weaviate
from weaviate.classes.config import Configure
from sentence_transformers import SentenceTransformer
from weaviate.classes.query import Filter
from weaviate.classes.query import MetadataQuery


client = weaviate.connect_to_local()

if client.collections.exists("Movies"):
    client.collections.delete("Movies")

client.collections.create(
    name = "Movies",
    vector_config=Configure.Vectors.self_provided()
)

movies = client.collections.get("Movies")

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "description": "A skilled thief enters people's dreams to steal secrets and plant ideas."
    },
    {
        "title": "The Matrix",
        "genre": "Sci-Fi",
        "description": "A hacker discovers that reality is a simulation controlled by intelligent machines."
    },
    {
        "title": "Avengers: Endgame",
        "genre": "Superhero",
        "description": "The Avengers assemble for one final battle to defeat Thanos and restore the universe."
    },
    {
        "title": "Spider-Man: No Way Home",
        "genre": "Superhero",
        "description": "Peter Parker seeks help from Doctor Strange after his identity is revealed to the world."
    },
    {
        "title": "The Shawshank Redemption",
        "genre": "Drama",
        "description": "A banker wrongly imprisoned builds friendships and never loses hope for freedom."
    },
    {
        "title": "The Pursuit of Happyness",
        "genre": "Drama",
        "description": "A struggling salesman fights homelessness while raising his young son."
    },
    {
        "title": "Jurassic Park",
        "genre": "Adventure",
        "description": "Scientists create a dinosaur theme park where prehistoric creatures escape their enclosures."
    },
    {
        "title": "Finding Nemo",
        "genre": "Animation",
        "description": "A clownfish travels across the ocean to rescue his son from a dentist's aquarium."
    },
    {
        "title": "The Conjuring",
        "genre": "Horror",
        "description": "Paranormal investigators help a family terrorized by a dark supernatural presence."
    },
    {
        "title": "Forrest Gump",
        "genre": "Drama",
        "description": "A kind-hearted man unintentionally witnesses and influences several historic events throughout his life."
    }
]

for document in documents:
    text = document["title"] +" "+ document["description"]
    embedding = model.encode(text)
    movies.data.insert(
        properties=document,
        vector= embedding.tolist()
    )
print("Insert Successfully")

# queries = [
#     "space mission",
#     "superhero",
#     "romantic movie",
#     "astronaut",
#     "joker",
#     "love story"
# ]

# for query in queries:
#     query_vector = model.encode(query)

#     response = movies.query.near_vector(
#         near_vector= query_vector.tolist(),
#         limit = 1
#     )

#     for res in response.objects:
#         print(res.properties["title"])

# query = "Entering people's dreams to steal information"
# query_vector = model.encode(query)

# response = movies.query.near_vector(
#     near_vector = query_vector.tolist(),
#     filters = Filter.by_property("genre").equal("Sci-Fi"),
#     limit = 3
# )

# for res in response.objects:
#     print(res.properties["title"])

queries = [
    "dream hacking",
    "space travel",
    "dinosaurs",
    "ocean adventure",
    "homeless father",
    "superhero battle",
    "haunted house",
    "computer simulation",
    "freedom after prison"
]

for query in queries:
    query_vector = model.encode(query)
    response = movies.query.near_vector(
        near_vector= query_vector.tolist(),
        limit = 1,
        return_metadata= MetadataQuery(distance = True)
    )

    # response = movies.query.hybrid(
    #     query = query,
    #     vector=query_vector.tolist(),
    #     alpha=0.8,
    #     limit=1,
    #     return_metadata = MetadataQuery(distance=True)
    # )

    for res in response.objects:
        print(res.properties["title"])
        print(res.metadata.distance)
        
client.close()