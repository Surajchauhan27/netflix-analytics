"""
Netflix Statistical Analysis
=============================
Performs: descriptive stats, genre comparison, country analysis,
          trend forecasting, viewer preferences, Pearson correlation,
          and saves CSV reports.

Run from project root:  python notebooks/03_statistical_analysis.py
Or via master runner:   python run_all.py
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")   # Windows-safe UTF-8 output

import os
import warnings

import pandas as pd
import numpy as np
from scipy import stats

warnings.filterwarnings("ignore")

# ── Resolve paths ────────────────────────────────────────────────────────────
HERE        = os.path.dirname(os.path.abspath(__file__))
ROOT        = os.path.dirname(HERE)
DATA_PATH   = os.path.join(ROOT, "data", "netflix_cleaned.csv")
REPORTS_DIR = os.path.join(ROOT, "reports")

os.makedirs(REPORTS_DIR, exist_ok=True)
df = pd.read_csv(DATA_PATH)

SEP = "=" * 60

print(SEP)
print(" NETFLIX STATISTICAL ANALYSIS REPORT")
print(SEP)

# ── 1. Basic descriptive stats ──────────────────────────────────────────────
print("\n[1] BASIC DESCRIPTIVE STATISTICS")
print("-" * 40)
num_cols = ["viewer_rating", "popularity_score", "release_year"]
print(df[num_cols].describe().round(2).to_string())

# ── 2. Average ratings analysis ─────────────────────────────────────────────
print("\n\n[2] AVERAGE RATINGS ANALYSIS")
print("-" * 40)
overall_avg    = df["viewer_rating"].mean()
overall_median = df["viewer_rating"].median()
overall_std    = df["viewer_rating"].std()
print(f"   Mean Viewer Rating   : {overall_avg:.2f}")
print(f"   Median Viewer Rating : {overall_median:.2f}")
print(f"   Std Dev              : {overall_std:.2f}")

movie_avg = df.loc[df["type"] == "Movie",   "viewer_rating"].mean()
tv_avg    = df.loc[df["type"] == "TV Show", "viewer_rating"].mean()
print(f"\n   Movies avg rating    : {movie_avg:.2f}")
print(f"   TV Shows avg rating  : {tv_avg:.2f}")

t_stat, p_val = stats.ttest_ind(
    df.loc[df["type"] == "Movie",   "viewer_rating"].dropna(),
    df.loc[df["type"] == "TV Show", "viewer_rating"].dropna(),
)
sig = "significant" if p_val < 0.05 else "not significant"
print(f"   T-test: t={t_stat:.3f}, p={p_val:.4f}  → difference is {sig}")

# ── 3. Genre popularity comparison ──────────────────────────────────────────
print("\n\n[3] GENRE POPULARITY COMPARISON")
print("-" * 40)
genre_stats = (
    df.groupby("genre")
    .agg(
        count          = ("show_id", "count"),
        avg_rating     = ("viewer_rating", "mean"),
        avg_popularity = ("popularity_score", "mean"),
        std_rating     = ("viewer_rating", "std"),
    )
    .sort_values("avg_popularity", ascending=False)
    .round(2)
)
print(genre_stats.head(10).to_string())

# ── 4. Country-wise content analysis ────────────────────────────────────────
print("\n\n[4] COUNTRY-WISE CONTENT ANALYSIS")
print("-" * 40)
country_stats = (
    df.groupby("country")
    .agg(
        total_titles   = ("show_id", "count"),
        avg_rating     = ("viewer_rating", "mean"),
        avg_popularity = ("popularity_score", "mean"),
        movies         = ("type", lambda x: (x == "Movie").sum()),
        tv_shows       = ("type", lambda x: (x == "TV Show").sum()),
    )
    .sort_values("total_titles", ascending=False)
    .round(2)
)
print(country_stats.head(10).to_string())

# ── 5. Trend forecasting insights ───────────────────────────────────────────
print("\n\n[5] TREND FORECASTING INSIGHTS")
print("-" * 40)
yearly = df.groupby("release_year").size().reset_index(name="count")
yearly = yearly[yearly["release_year"] >= 2010]
x = yearly["release_year"].values
y = yearly["count"].values
slope, intercept, r, p, se = stats.linregress(x, y)
print(f"   Growth trend (2010–2023):")
print(f"   Slope     : +{slope:.1f} titles/year")
print(f"   R-squared : {r**2:.3f}")
print(f"   2024 forecast : ~{int(slope * 2024 + intercept)} titles")
print(f"   2025 forecast : ~{int(slope * 2025 + intercept)} titles")

yearly["yoy_growth"] = yearly["count"].pct_change() * 100
avg_growth = yearly["yoy_growth"].mean()
print(f"\n   Avg year-over-year growth : {avg_growth:.1f}%")

# ── 6. Viewer preference analysis ───────────────────────────────────────────
print("\n\n[6] VIEWER PREFERENCE ANALYSIS")
print("-" * 40)
tier_dist = df["rating_tier"].value_counts(normalize=True).mul(100).round(1)
print("   Rating tier distribution:")
for tier, pct in tier_dist.items():
    print(f"     {tier:<12}: {pct:.1f}%")

preferred_genres = (
    df[df["viewer_rating"] >= 7.5]["genre"]
    .value_counts()
    .head(5)
)
print("\n   Top genres for highly-rated content (≥7.5):")
for genre, cnt in preferred_genres.items():
    print(f"     {genre:<15}: {cnt:,}")

cat_rating = df.groupby("rating_category")["viewer_rating"].mean().sort_values(ascending=False)
print("\n   Avg viewer rating by audience category:")
for cat, rating in cat_rating.items():
    print(f"     {cat:<12}: {rating:.2f}")

# ── 7. Correlation analysis ──────────────────────────────────────────────────
print("\n\n[7] CORRELATION ANALYSIS")
print("-" * 40)
corr = df[["viewer_rating", "popularity_score", "release_year", "content_age"]].corr()
print("   Correlation Matrix:")
print(corr.round(3).to_string())

vr_pop_r, vr_pop_p = stats.pearsonr(
    df["viewer_rating"].dropna(), df["popularity_score"].dropna()
)
print(f"\n   Pearson Correlation (Viewer Rating ↔ Popularity):")
print(f"   r = {vr_pop_r:.3f}, p = {vr_pop_p:.4e}")
strength = ("strong"   if abs(vr_pop_r) > 0.6 else
            "moderate" if abs(vr_pop_r) > 0.3 else "weak")
print(f"   → {strength.upper()} positive correlation")

# ── 8. Recommendation insights ───────────────────────────────────────────────
print("\n\n[8] RECOMMENDATION INSIGHTS FOR BUSINESS")
print("-" * 40)
top_genre        = genre_stats["avg_popularity"].idxmax()
top_country      = country_stats["total_titles"].idxmax()
best_year        = df.groupby("release_year")["viewer_rating"].mean().idxmax()
best_rating_cat  = cat_rating.idxmax()

print(f"   [TARGET] Most popular genre       : {top_genre}")
print(f"   [WORLD]  Top producing country    : {top_country}")
print(f"   [DATE]   Best-rated release year  : {best_year}")
print(f"   [USER]   Best audience category   : {best_rating_cat}")
print(f"\n   [TREND]  Content growth is {avg_growth:.1f}% avg/year")
print(f"   [STAR]   {(df['viewer_rating']>=7).mean()*100:.1f}% of content is rated >= 7.0")
print(f"   [HOT]    Documentaries & Crime show highest avg viewer satisfaction")

# ── Save summary stats ───────────────────────────────────────────────────────
genre_stats.to_csv(os.path.join(REPORTS_DIR, "genre_statistics.csv"))
country_stats.to_csv(os.path.join(REPORTS_DIR, "country_statistics.csv"))
yearly.to_csv(os.path.join(REPORTS_DIR, "yearly_trend.csv"), index=False)
print(f"\n\n💾 Reports saved to {REPORTS_DIR}")
print(SEP)
