"""
Netflix Dataset Generator
==========================
Generates a realistic 5,500-row synthetic Netflix dataset for analysis.
Adds ~3% duplicates to simulate real-world messy data.

Run from project root:  python data/generate_dataset.py
"""

import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

np.random.seed(42)
random.seed(42)

# ── Resolve output path relative to this script ──────────────────────────────
HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, "netflix_raw.csv")

# ── Reference data ───────────────────────────────────────────────────────────
GENRES = [
    "Drama", "Comedy", "Action", "Thriller", "Horror", "Romance",
    "Documentary", "Sci-Fi", "Animation", "Crime", "Fantasy", "Mystery",
    "Adventure", "Biography", "History", "Music", "Sport", "War",
    "Family", "Reality TV",
]

COUNTRIES = [
    "United States", "India", "United Kingdom", "Canada", "France",
    "Germany", "Japan", "South Korea", "Spain", "Mexico", "Brazil",
    "Australia", "Italy", "Turkey", "Nigeria", "Argentina", "Thailand",
    "China", "Denmark", "Sweden",
]

RATINGS = ["G", "PG", "PG-13", "R", "NC-17", "TV-Y", "TV-G", "TV-PG",
           "TV-14", "TV-MA", "NR"]

DIRECTORS = [
    "David Fincher", "Martin Scorsese", "Christopher Nolan", "Ava DuVernay",
    "Ryan Murphy", "Shonda Rhimes", "Bong Joon-ho", "Guillermo del Toro",
    "Spike Lee", "Sofia Coppola", "Jordan Peele", "Greta Gerwig",
    "Alfonso Cuarón", "Denis Villeneuve", "Taika Waititi", "Reed Morano",
    "Barry Jenkins", "Adam McKay", "Kathryn Bigelow", "Steven Soderbergh",
    "Mike Flanagan", "James Wan", "Lana Wachowski", "Wim Wenders",
    "Park Chan-wook", "Hirokazu Kore-eda", "Yorgos Lanthimos",
    "Céline Sciamma", "Xavier Dolan", "Andrea Arnold",
]

CAST_NAMES = [
    "Leonardo DiCaprio", "Meryl Streep", "Viola Davis", "Idris Elba",
    "Sandra Oh", "Chadwick Boseman", "Jennifer Aniston", "Denzel Washington",
    "Cate Blanchett", "Ryan Reynolds", "Zendaya", "Oscar Isaac",
    "Lupita Nyong'o", "Tom Hanks", "Tilda Swinton", "Michael B. Jordan",
    "Anya Taylor-Joy", "Anthony Hopkins", "Regina King", "Pedro Pascal",
    "Florence Pugh", "Dev Patel", "Awkwafina", "John Cho",
    "Halle Berry", "Jamie Foxx", "Nicole Kidman", "Hugh Jackman",
    "Taraji P. Henson", "Jessica Chastain",
]

TITLE_ADJECTIVES = [
    "Dark", "Last", "First", "Final", "Lost", "Hidden", "Secret", "Broken",
    "Wild", "Silent", "Burning", "Frozen", "Golden", "Black", "White",
    "Red", "Blue", "Deep", "High", "True",
]
TITLE_NOUNS = [
    "Kingdom", "Night", "Hour", "Season", "Heart", "Shadow", "Dream",
    "Storm", "Fire", "Land", "Road", "Truth", "Game", "Code", "Signal",
    "Light", "Voice", "Promise", "Journey", "Legacy",
]


def gen_title(idx: int) -> str:
    return f"The {random.choice(TITLE_ADJECTIVES)} {random.choice(TITLE_NOUNS)} {idx}"


def gen_duration(content_type: str) -> str:
    if content_type == "Movie":
        return f"{random.randint(70, 180)} min"
    seasons = random.randint(1, 8)
    return f"{seasons} Season{'s' if seasons > 1 else ''}"


def gen_date_added(release_year: int) -> str:
    start = datetime(max(release_year, 2010), 1, 1)
    end   = datetime(2023, 12, 31)
    delta = (end - start).days
    if delta <= 0:
        return start.strftime("%B %d, %Y")
    return (start + timedelta(days=random.randint(0, delta))).strftime("%B %d, %Y")


def gen_description(genre: str, title: str) -> str:
    templates = {
        "Drama":       f"An emotional and gripping story that explores human relationships in '{title}'.",
        "Comedy":      f"A hilarious journey filled with laughs and unexpected twists in '{title}'.",
        "Action":      f"High-octane action sequences drive the adrenaline-pumping plot of '{title}'.",
        "Thriller":    f"Suspense builds to a fever pitch in this edge-of-your-seat thriller '{title}'.",
        "Horror":      f"Terror lurks around every corner in this spine-chilling horror '{title}'.",
        "Romance":     f"A heartfelt love story unfolds with passion and longing in '{title}'.",
        "Documentary": f"An eye-opening documentary that reveals untold stories in '{title}'.",
        "Sci-Fi":      f"Futuristic technology and alien worlds collide in the epic '{title}'.",
        "Animation":   f"Stunning visuals bring this animated adventure to life in '{title}'.",
        "Crime":       f"A gripping crime story full of twists, betrayal, and justice in '{title}'.",
    }
    return templates.get(genre, f"An engaging and thought-provoking story presented in '{title}'.")


# ── Build dataset ─────────────────────────────────────────────────────────────
N       = 5500
records = []

for i in range(1, N + 1):
    content_type = random.choices(["Movie", "TV Show"], weights=[65, 35])[0]
    genre        = random.choice(GENRES)
    country      = random.choices(
        COUNTRIES,
        weights=[30, 15, 10, 7, 6, 5, 4, 4, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1],
    )[0]
    release_year = random.randint(2000, 2023)
    rating       = random.choices(
        RATINGS,
        weights=[2, 5, 15, 20, 3, 3, 4, 8, 15, 20, 5],
    )[0]

    # Viewer rating: genres have different mean scores
    genre_bias = {
        "Documentary": 0.4,  "Crime": 0.3,     "Drama": 0.2,    "Thriller": 0.15,
        "Sci-Fi": 0.1,       "Action": 0.0,    "Comedy": 0.05,  "Romance": -0.1,
        "Horror": -0.05,     "Reality TV": -0.3, "Animation": 0.2,
    }.get(genre, 0.0)

    viewer_rating    = round(np.clip(np.random.normal(6.5 + genre_bias, 1.2), 1, 10), 1)
    popularity_score = round(np.clip(viewer_rating * 8 + np.random.normal(0, 10), 10, 100), 1)
    cast             = ", ".join(random.sample(CAST_NAMES, random.randint(2, 5)))
    title            = gen_title(i)

    records.append({
        "show_id":          f"s{i:05d}",
        "title":            title,
        "type":             content_type,
        "genre":            genre,
        "director":         random.choice(DIRECTORS) if random.random() > 0.15 else np.nan,
        "cast":             cast,
        "country":          country,
        "release_year":     release_year,
        "date_added":       gen_date_added(release_year) if random.random() > 0.05 else np.nan,
        "duration":         gen_duration(content_type),
        "rating":           rating if random.random() > 0.03 else np.nan,
        "description":      gen_description(genre, title),
        "viewer_rating":    viewer_rating if random.random() > 0.04 else np.nan,
        "popularity_score": popularity_score,
    })

df = pd.DataFrame(records)

# Inject ~3% duplicates to simulate messy real-world data
dup_idx = df.sample(frac=0.03, random_state=7).index
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

df.to_csv(OUT, index=False)
print(f"✅ Dataset generated: {len(df):,} rows × {df.shape[1]} columns")
print(f"   Saved → {OUT}")
print(df.head(3).to_string())
