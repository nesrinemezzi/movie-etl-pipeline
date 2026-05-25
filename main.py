from extract.extract_movies import df
from transform.transform_movies import transform_movies
from load.load_movies import load_movies

print("Starting ETL pipeline...")

# Transform data
transformed_df = transform_movies(df)

# Save transformed data
transformed_df.to_csv("data/transformed_movies.csv", index=False)

# Load into PostgreSQL
load_movies(transformed_df)

print("ETL pipeline completed successfully!")