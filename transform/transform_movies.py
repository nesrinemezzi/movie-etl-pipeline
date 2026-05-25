import pandas as pd

def transform_movies(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove rows with missing titles
    df = df.dropna(subset=["title"])

    # Convert release_date to datetime
    df["release_date"] = pd.to_datetime(df["release_date"])

    # Create release_year column
    df["release_year"] = df["release_date"].dt.year

    # Round ratings
    df["rating"] = df["rating"].round(1)

    return df
