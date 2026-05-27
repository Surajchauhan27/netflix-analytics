"""
Netflix Data Cleaning Script
============================
Handles: missing values, duplicates, date formatting,
         genre standardisation, rating cleanup, country normalisation,
         duration formatting, and feature engineering.

Run from project root:  python notebooks/01_data_cleaning.py
Or via master runner:   python run_all.py
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")   # Windows-safe UTF-8 output

import pandas as pd
import numpy as np
import os

# ── Resolve paths relative to this script's location ────────────────────────
HERE  = os.path.dirname(os.path.abspath(__file__))
ROOT  = os.path.dirname(HERE)
RAW   = os.path.join(ROOT, "data", "netflix_raw.csv")
CLEAN = os.path.join(ROOT, "data", "netflix_cleaned.csv")

df = pd.read_csv(RAW)
print("=" * 60)
print("NETFLIX DATA CLEANING PIPELINE")
print("=" * 60)
print(f"\n[IN] Raw dataset shape : {df.shape[0]:,} rows x {df.shape[1]} columns")

# ── 1. Duplicate removal ────────────────────────────────────────────────────
before = len(df)
df.drop_duplicates(subset=["title", "type", "release_year"], inplace=True)
print(f"\n[DEL] Duplicates removed : {before - len(df):,}  ->  {len(df):,} rows remain")

# ── 2. Missing-value handling ───────────────────────────────────────────────
print("\n[CHECK] Missing values (before):")
missing = df.isnull().sum()
print(missing[missing > 0].to_string() if missing.sum() > 0 else "   None!")

# Director – fill with "Unknown Director"
df["director"] = df["director"].fillna("Unknown Director")

# Rating – fill with mode
rating_mode = df["rating"].mode()[0]
df["rating"] = df["rating"].fillna(rating_mode)

# Viewer rating – fill with genre median
df["viewer_rating"] = df.groupby("genre")["viewer_rating"].transform(
    lambda x: x.fillna(x.median())
)
# Any remaining (unseen genres) → overall median
df["viewer_rating"] = df["viewer_rating"].fillna(df["viewer_rating"].median())

# Date added – derive from release year (approximate)
df["date_added"] = df["date_added"].fillna(
    df["release_year"].apply(lambda y: f"January 01, {y + 1}")
)

print("\n[OK] Missing values (after):")
remaining = df.isnull().sum()
print(remaining[remaining > 0].to_string() if remaining.sum() > 0 else "   None!")

# ── 3. Date formatting ──────────────────────────────────────────────────────
df["date_added_clean"] = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")
df["year_added"]       = df["date_added_clean"].dt.year
df["month_added"]      = df["date_added_clean"].dt.month
df["month_name_added"] = df["date_added_clean"].dt.strftime("%B")
print(f"\n[DATE] Date formatting : {df['date_added_clean'].notna().sum():,} valid dates parsed")

# ── 4. Genre standardisation ────────────────────────────────────────────────
genre_map = {
    "sci-fi": "Sci-Fi", "scifi": "Sci-Fi", "science fiction": "Sci-Fi",
    "docu": "Documentary", "docs": "Documentary",
    "rom-com": "Romance", "romantic comedy": "Romance",
    "action & adventure": "Action", "action/adventure": "Action",
    "kids": "Family", "children": "Family",
    "reality": "Reality TV",
}
df["genre"] = (
    df["genre"]
    .str.strip()
    .str.title()
    .replace(genre_map, regex=False)
)
print(f"\n[GENRE] Unique genres after standardisation : {df['genre'].nunique()}")

# ── 5. Rating cleanup ───────────────────────────────────────────────────────
valid_ratings = {"G", "PG", "PG-13", "R", "NC-17",
                 "TV-Y", "TV-G", "TV-PG", "TV-14", "TV-MA", "NR"}
df["rating"] = df["rating"].str.strip().str.upper()
df.loc[~df["rating"].isin(valid_ratings), "rating"] = "NR"

# Rating category
def rating_category(r):
    if r in {"G", "TV-Y", "TV-G"}:
        return "Kids"
    elif r in {"PG", "TV-PG"}:
        return "Family"
    elif r in {"PG-13", "TV-14"}:
        return "Teen"
    elif r in {"R", "TV-MA", "NC-17"}:
        return "Adult"
    return "Unrated"

df["rating_category"] = df["rating"].apply(rating_category)
print(f"[RATING] Rating categories : {df['rating_category'].value_counts().to_dict()}")

# ── 6. Country normalisation ────────────────────────────────────────────────
country_map = {
    "USA": "United States", "US": "United States", "U.S.": "United States",
    "UK": "United Kingdom", "U.K.": "United Kingdom", "Great Britain": "United Kingdom",
    "South Korea": "South Korea", "Korea": "South Korea",
    "Mex": "Mexico",
}
df["country"] = df["country"].str.strip().replace(country_map)
print(f"[COUNTRY] Unique countries : {df['country'].nunique()}")

# ── 7. Duration formatting ──────────────────────────────────────────────────
def parse_duration(row):
    dur = str(row["duration"])
    if "min" in dur:
        try:
            return int(dur.replace("min", "").strip()), "Minutes", np.nan
        except ValueError:
            pass
    if "Season" in dur:
        try:
            seasons = int(dur.split()[0])
            return np.nan, "Seasons", seasons
        except ValueError:
            pass
    return np.nan, "Unknown", np.nan

df[["duration_value", "duration_unit", "num_seasons"]] = pd.DataFrame(
    df.apply(parse_duration, axis=1).tolist(), index=df.index
)

movie_avg  = df.loc[df["type"] == "Movie",   "duration_value"].mean()
tvshow_avg = df.loc[df["type"] == "TV Show", "num_seasons"].mean()
print(f"\n[DURATION] Avg movie duration : {movie_avg:.0f} min")
print(f"[TV]      Avg TV show seasons: {tvshow_avg:.1f}")

# ── 8. Derived features ─────────────────────────────────────────────────────
df["content_age"]      = 2024 - df["release_year"]
df["viewer_rating"]    = df["viewer_rating"].round(1)
df["popularity_score"] = df["popularity_score"].round(1)

# Viewer rating tier
def rating_tier(score):
    if score >= 8:   return "Excellent"
    elif score >= 6: return "Good"
    elif score >= 4: return "Average"
    return "Poor"

df["rating_tier"] = df["viewer_rating"].apply(rating_tier)

# ── 9. Final cleanup ────────────────────────────────────────────────────────
df.drop(columns=["date_added", "date_added_clean"], inplace=True)
df.reset_index(drop=True, inplace=True)

# ── Save ────────────────────────────────────────────────────────────────────
df.to_csv(CLEAN, index=False)
print(f"\n[SAVE] Cleaned dataset saved -> {CLEAN}")
print(f"   Final shape : {df.shape[0]:,} rows x {df.shape[1]} columns")
print("\nColumn list:")
for c in df.columns:
    print(f"   • {c}")
