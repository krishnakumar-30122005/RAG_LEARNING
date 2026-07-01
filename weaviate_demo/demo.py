import weaviate
from weaviate.classes.config import Configure

client = weaviate.connect_to_local()
print(client.is_ready())

# creating a collections in weaviate

if client.collections.exists("Movies"):
    client.collections.delete("Movies")

movies = client.collections.create(
    name = "Movies",
    vectorizer_config= Configure.Vectorizer.none()
)
print("Successfully collections created")

collections = client.collections.list_all()
print(collections)

# Create the object for the collections

movies = client.collections.get("Movies")

movies.data.insert(
    properties={
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "description": "Astronauts travel through a wormhole."
    }
)

movies.data.insert(
    properties={
        "title": "Titanic",
        "genre": "Romance",
        "description": "Love story on a ship."
    }
)

movies.data.insert(
    properties={
        "title": "The Dark Knight",
        "genre": "Action",
        "description": "Batman fights Joker."
    }
)

print("Objects inserted successfully!")

response = movies.query.fetch_objects()

for obj in response.objects:
    print(obj.properties)




client.close()