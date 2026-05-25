# Movie Analytics ETL Pipeline

## Project Overview

This project is a Data Engineering ETL pipeline built using Python and PostgreSQL.

The pipeline extracts movie data from the TMDB API, transforms and cleans the data using Pandas, then loads the processed data into a PostgreSQL database.

---

# Project Architecture

TMDB API
↓
Extract
↓
Transform
↓
PostgreSQL

---

# Tech Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Requests
- TMDB API
- dotenv

---

# Features

- Extract movie data from TMDB API
- Transform and clean data
- Create structured movie dataset
- Store transformed data in PostgreSQL
- Save transformed CSV backup
- Modular ETL architecture

---

# Project Structure

movie-etl-pipeline/
│
├── extract/
│ └── extract_movies.py
│
├── transform/
│ └── transform_movies.py
│
├── load/
│ └── load_movies.py
│
├── data/
│ └── transformed_movies.csv
│
├── sql/
│
├── main.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore

---

# ETL Pipeline Workflow

## 1. Extract

Movie data is fetched from the TMDB API using HTTP requests.

Example extracted fields:

- movie_id
- title
- release_date
- rating
- popularity
- language

---

## 2. Transform

The transformation step:

- removes duplicates
- removes missing values
- converts release dates to datetime
- creates release year column
- rounds ratings

---

## 3. Load

The transformed dataset is loaded into PostgreSQL using SQLAlchemy.

Table created:

- movies

---

# Database

Database used:

- PostgreSQL

Database name:

movie_etl

---

# Installation

## Clone repository

```bash
git clone <your_repository_url>
```

---

## Create virtual environment

### Windows

```bash
python -m venv venv
venv\\Scripts\\activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file and add:

```env
TMDB_API_KEY=your_api_key

DB_USER=your_user_name
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=your_port
DB_NAME=movie_etl
```

---

# Run The Project

```bash
python main.py
```

---

# Example Output

The pipeline:

- extracts movie data
- transforms the dataset
- stores data inside PostgreSQL
- saves transformed CSV files

---

# Author

Nesrine Mezzi, a beginner data engineer. trying to impove my skills by this project.
