import requests
import os
from dotenv import load_dotenv
import pandas as pd

# Load variables from .env
load_dotenv()

# Get API key
API_KEY = os.getenv("TMDB_API_KEY")

# API URL
url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}"

# Send request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Get movies list
movies = data["results"]

# Empty list for cleaned movie data
movies_list = []

# Loop through movies
for movie in movies:
    movie_data = {
        "movie_id": movie["id"],
        "title": movie["title"],
        "release_date": movie["release_date"],
        "rating": movie["vote_average"],
        "popularity": movie["popularity"],
        "language": movie["original_language"]
    }

    movies_list.append(movie_data)


# Convert to DataFrame
df = pd.DataFrame(movies_list)

# Print first rows
print(df.head())

# Save row extracted data
df.to_csv("data/raw_movies.csv", index=False)
