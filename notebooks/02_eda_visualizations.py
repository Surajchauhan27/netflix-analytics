"""
Netflix EDA — Exploratory Data Analysis
========================================
Generates 12 professional Netflix-themed visualisations saved to screenshots/.

Run from project root:  python notebooks/02_eda_visualizations.py
Or via master runner:   python run_all.py
"""

import sys
sys.stdout.reconfigure(encoding="utf-8")   # Windows-safe UTF-8 output

import os
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

# ── Resolve paths ────────────────────────────────────────────────────────────
HERE        = os.path.dirname(os.path.abspath(__file__))
ROOT        = os.path.dirname(HERE)
DATA_PATH   = os.path.join(ROOT, "data", "netflix_cleaned.csv")
SHOTS_DIR   = os.path.join(ROOT, "screenshots")

os.makedirs(SHOTS_DIR, exist_ok=True)
df = pd.read_csv(DATA_PATH)

# ── Netflix colour palette ───────────────────────────────────────────────────
NETFLIX_RED  = "#E50914"
NETFLIX_DARK = "#141414"
NETFLIX_GRAY = "#564D4D"
WHITE        = "#FFFFFF"
ACCENT1      = "#F5C518"
ACCENT2      = "#00B4D8"
ACCENT3      = "#06D6A0"
PALETTE      = [
    NETFLIX_RED, ACCENT2, ACCENT3, ACCENT1,
    "#FF6B6B", "#C77DFF", "#FF9F1C", "#2EC4B6",
    "#E71D36", "#F7B731", "#48CAE4", "#74B816",
    "#FF595E", "#FFCA3A", "#6A4C93", "#1982C4",
    "#8AC926", "#FF595E", "#6A4C93", "#1982C4",
]

plt.rcParams.update({
    "figure.facecolor": NETFLIX_DARK,
    "axes.facecolor":   "#1C1C1C",
    "axes.edgecolor":   "#333333",
    "axes.labelcolor":  WHITE,
    "xtick.color":      "#AAAAAA",
    "ytick.color":      "#AAAAAA",
    "text.color":       WHITE,
    "grid.color":       "#333333",
    "grid.linestyle":   "--",
    "grid.alpha":       0.5,
    "font.family":      "DejaVu Sans",
    "axes.titlesize":   14,
    "axes.labelsize":   11,
})


def save_fig(name: str) -> None:
    path = os.path.join(SHOTS_DIR, name)
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=NETFLIX_DARK)
    plt.close()
    print(f"   [SAVED] -> {path}")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 1 — Movies vs TV Shows (donut)
# ═══════════════════════════════════════════════════════════════════════════════
print("\n[CHART 1] Movies vs TV Shows")
counts = df["type"].value_counts()
fig, ax = plt.subplots(figsize=(8, 6))
wedges, texts, autotexts = ax.pie(
    counts, labels=counts.index, colors=[NETFLIX_RED, ACCENT2],
    autopct="%1.1f%%", startangle=90,
    wedgeprops=dict(width=0.55, edgecolor=NETFLIX_DARK, linewidth=3),
    textprops={"color": WHITE, "fontsize": 13},
)
for at in autotexts:
    at.set_fontsize(14); at.set_color(WHITE)
ax.set_title("Movies vs TV Shows Distribution", fontsize=16, fontweight="bold",
             color=NETFLIX_RED, pad=20)
centre = plt.Circle((0, 0), 0.35, color=NETFLIX_DARK)
ax.add_artist(centre)
ax.text(0, 0, f"Total\n{len(df):,}", ha="center", va="center",
        fontsize=12, color=WHITE, fontweight="bold")
save_fig("01_movies_vs_tvshows.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 — Top 10 Genres (horizontal bar)
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 2] Top 10 Genres")
top_genres = df["genre"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top_genres.index[::-1], top_genres.values[::-1],
               color=PALETTE[:10], edgecolor="none", height=0.65)
for bar, val in zip(bars, top_genres.values[::-1]):
    ax.text(val + 20, bar.get_y() + bar.get_height() / 2,
            f"{val:,}", va="center", fontsize=10, color=WHITE)
ax.set_xlabel("Number of Titles")
ax.set_title("Top 10 Genres on Netflix", fontsize=16, fontweight="bold",
             color=NETFLIX_RED)
ax.grid(axis="x"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("02_top_genres.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 — Yearly Content Growth
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 3] Yearly Content Growth")
yearly = df.groupby(["release_year", "type"]).size().unstack(fill_value=0)
yearly = yearly[yearly.index >= 2000]
fig, ax = plt.subplots(figsize=(14, 6))
x       = yearly.index
movies  = yearly.get("Movie",   0)
tvshows = yearly.get("TV Show", 0)
ax.fill_between(x, movies,  alpha=0.3, color=NETFLIX_RED)
ax.fill_between(x, tvshows, alpha=0.3, color=ACCENT2)
ax.plot(x, movies,  color=NETFLIX_RED, lw=2.5, label="Movies",   marker="o", ms=4)
ax.plot(x, tvshows, color=ACCENT2,     lw=2.5, label="TV Shows", marker="s", ms=4)
ax.set_xlabel("Release Year"); ax.set_ylabel("Number of Titles")
ax.set_title("Yearly Content Growth (2000–2023)", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.legend(fontsize=12); ax.grid(True)
plt.tight_layout(); save_fig("03_yearly_content_growth.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 — Top 10 Countries
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 4] Country Distribution")
top_countries = df["country"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 6))
colors = [NETFLIX_RED if i == 0 else "#444444" for i in range(10)]
bars = ax.bar(top_countries.index, top_countries.values, color=colors,
              edgecolor="none", width=0.65)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10,
            f"{bar.get_height():,}", ha="center", fontsize=9, color=WHITE)
ax.set_xlabel("Country"); ax.set_ylabel("Number of Titles")
ax.set_title("Top 10 Content-Producing Countries", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
plt.xticks(rotation=30, ha="right"); ax.grid(axis="y"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("04_country_distribution.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 — Ratings Distribution
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 5] Ratings Distribution")
rating_counts = df["rating"].value_counts()
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(rating_counts.index, rating_counts.values,
              color=PALETTE[:len(rating_counts)], edgecolor="none", width=0.7)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
            f"{int(bar.get_height()):,}", ha="center", fontsize=9, color=WHITE)
ax.set_xlabel("Rating"); ax.set_ylabel("Count")
ax.set_title("Content Ratings Distribution", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.grid(axis="y"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("05_ratings_distribution.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 6 — Viewer Rating Histogram
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 6] Viewer Rating Distribution")
fig, ax = plt.subplots(figsize=(10, 5))
n, bins, patches = ax.hist(df["viewer_rating"].dropna(), bins=30,
                            color=NETFLIX_RED, edgecolor=NETFLIX_DARK, alpha=0.85)
avg = df["viewer_rating"].mean()
ax.axvline(avg, color=ACCENT1, lw=2.5, linestyle="--",
           label=f"Mean: {avg:.2f}")
ax.set_xlabel("Viewer Rating (1–10)"); ax.set_ylabel("Count")
ax.set_title("Viewer Rating Distribution", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.legend(fontsize=12); ax.grid(axis="y"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("06_viewer_rating_dist.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 7 — Avg Viewer Rating by Genre
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 7] Avg Rating by Genre")
genre_rating = (
    df.groupby("genre")["viewer_rating"]
    .mean()
    .sort_values(ascending=False)
    .head(12)
)
fig, ax = plt.subplots(figsize=(12, 6))
clrs = [NETFLIX_RED if v == genre_rating.max() else "#555555"
        for v in genre_rating.values]
bars = ax.barh(genre_rating.index[::-1], genre_rating.values[::-1],
               color=clrs[::-1], height=0.65)
for bar, val in zip(bars, genre_rating.values[::-1]):
    ax.text(val + 0.02, bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}", va="center", fontsize=10, color=WHITE)
ax.set_xlabel("Average Viewer Rating"); ax.set_xlim(0, 10)
ax.set_title("Average Viewer Rating by Genre", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.grid(axis="x"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("07_avg_rating_by_genre.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 8 — Popularity vs Rating (scatter)
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 8] Popularity vs Rating Scatter")
sample = df.dropna(subset=["viewer_rating", "popularity_score"]).sample(800, random_state=1)
fig, ax = plt.subplots(figsize=(10, 7))
sc = ax.scatter(
    sample["viewer_rating"], sample["popularity_score"],
    c=sample["viewer_rating"], cmap="RdYlGn",
    alpha=0.6, s=30, edgecolors="none",
)
m, b = np.polyfit(sample["viewer_rating"], sample["popularity_score"], 1)
x_line = np.linspace(1, 10, 100)
corr_r = sample["viewer_rating"].corr(sample["popularity_score"])
ax.plot(x_line, m * x_line + b, color=NETFLIX_RED, lw=2.5,
        linestyle="--", label=f"Trend line (r={corr_r:.2f})")
cbar = plt.colorbar(sc, ax=ax)
cbar.set_label("Viewer Rating", color=WHITE)
cbar.ax.yaxis.set_tick_params(color=WHITE)
plt.setp(cbar.ax.yaxis.get_ticklabels(), color=WHITE)
ax.set_xlabel("Viewer Rating (1–10)"); ax.set_ylabel("Popularity Score")
ax.set_title("Popularity Score vs Viewer Rating", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.legend(fontsize=11); ax.grid(True)
plt.tight_layout(); save_fig("08_popularity_vs_rating.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 9 — Monthly Content Added
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 9] Monthly Content Added")
month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
monthly = df["month_name_added"].value_counts().reindex(month_order, fill_value=0)
fig, ax = plt.subplots(figsize=(12, 5))
bars = ax.bar(monthly.index, monthly.values,
              color=[NETFLIX_RED if v == monthly.max() else "#444444"
                     for v in monthly.values],
              edgecolor="none", width=0.7)
ax.set_xlabel("Month"); ax.set_ylabel("Titles Added")
ax.set_title("Content Added to Netflix by Month", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
plt.xticks(rotation=30, ha="right"); ax.grid(axis="y"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("09_monthly_content_added.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 10 — Rating Category Breakdown (grouped bar)
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 10] Rating Category by Type")
cat_type   = df.groupby(["rating_category", "type"]).size().unstack(fill_value=0)
categories = ["Kids", "Family", "Teen", "Adult", "Unrated"]
cat_type   = cat_type.reindex(categories, fill_value=0)
x = np.arange(len(categories)); w = 0.35
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(x - w/2, cat_type.get("Movie",   0), w, label="Movie",   color=NETFLIX_RED, edgecolor="none")
ax.bar(x + w/2, cat_type.get("TV Show", 0), w, label="TV Show", color=ACCENT2,     edgecolor="none")
ax.set_xticks(x); ax.set_xticklabels(categories)
ax.set_xlabel("Rating Category"); ax.set_ylabel("Count")
ax.set_title("Rating Category by Content Type", fontsize=16,
             fontweight="bold", color=NETFLIX_RED)
ax.legend(fontsize=12); ax.grid(axis="y"); ax.set_axisbelow(True)
plt.tight_layout(); save_fig("10_rating_category_by_type.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 11 — Genre × Rating Heatmap
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 11] Genre x Rating Category Heatmap")
top10 = df["genre"].value_counts().head(10).index.tolist()
pivot = (
    df[df["genre"].isin(top10)]
    .groupby(["genre", "rating_category"])["viewer_rating"]
    .mean()
    .unstack(fill_value=0)
)
cats  = [c for c in ["Kids", "Family", "Teen", "Adult", "Unrated"] if c in pivot.columns]
pivot = pivot[cats]
fig, ax = plt.subplots(figsize=(10, 7))
im = ax.imshow(pivot.values, cmap="RdYlGn", aspect="auto", vmin=4, vmax=9)
ax.set_xticks(range(len(cats)));   ax.set_xticklabels(cats)
ax.set_yticks(range(len(pivot)));  ax.set_yticklabels(pivot.index)
for i in range(len(pivot)):
    for j in range(len(cats)):
        val = pivot.values[i, j]
        ax.text(j, i, f"{val:.1f}", ha="center", va="center",
                fontsize=10, color="black" if val > 6 else "white")
plt.colorbar(im, ax=ax, label="Avg Viewer Rating")
ax.set_title("Avg Viewer Rating: Genre × Audience Category",
             fontsize=14, fontweight="bold", color=NETFLIX_RED)
plt.tight_layout(); save_fig("11_genre_rating_heatmap.png")

# ═══════════════════════════════════════════════════════════════════════════════
# CHART 12 — Dashboard Summary (4-panel overview)
# ═══════════════════════════════════════════════════════════════════════════════
print("[CHART 12] Summary Dashboard")
fig = plt.figure(figsize=(16, 10), facecolor=NETFLIX_DARK)
fig.suptitle("Netflix Content Analytics — Executive Summary",
             fontsize=20, fontweight="bold", color=NETFLIX_RED, y=0.98)
gs = GridSpec(2, 3, figure=fig, wspace=0.35, hspace=0.45)

# ── KPIs
kpi_ax = fig.add_subplot(gs[0, 0])
kpi_ax.set_facecolor("#1C1C1C")
kpi_ax.axis("off")
kpis = [
    ("Total Titles",  f"{len(df):,}",                          NETFLIX_RED),
    ("Movies",        f"{(df['type']=='Movie').sum():,}",       ACCENT2),
    ("TV Shows",      f"{(df['type']=='TV Show').sum():,}",     ACCENT3),
    ("Avg Rating",    f"{df['viewer_rating'].mean():.2f}",      ACCENT1),
]
for i, (label, val, color) in enumerate(kpis):
    y = 0.85 - i * 0.22
    kpi_ax.text(0.5, y,        val,   ha="center", fontsize=22, fontweight="bold",
                color=color,   transform=kpi_ax.transAxes)
    kpi_ax.text(0.5, y - 0.08, label, ha="center", fontsize=10, color="#AAAAAA",
                transform=kpi_ax.transAxes)
kpi_ax.set_title("Key Metrics", color=WHITE, fontsize=13, pad=10)

# ── Top 5 Genres bar
ax2 = fig.add_subplot(gs[0, 1:])
ax2.set_facecolor("#1C1C1C")
top5g = df["genre"].value_counts().head(5)
ax2.barh(top5g.index[::-1], top5g.values[::-1], color=PALETTE[:5], height=0.6)
ax2.set_title("Top 5 Genres", color=WHITE, fontsize=13)
ax2.grid(axis="x"); ax2.set_axisbelow(True)

# ── Yearly trend
ax3 = fig.add_subplot(gs[1, :2])
ax3.set_facecolor("#1C1C1C")
y_all = df.groupby("release_year").size()
y_all = y_all[y_all.index >= 2005]
ax3.fill_between(y_all.index, y_all.values, alpha=0.3, color=NETFLIX_RED)
ax3.plot(y_all.index, y_all.values, color=NETFLIX_RED, lw=2.5)
ax3.set_title("Content Growth (2005–2023)", color=WHITE, fontsize=13)
ax3.grid(True)

# ── Rating tier donut
ax4 = fig.add_subplot(gs[1, 2])
ax4.set_facecolor("#1C1C1C")
tier_counts = df["rating_tier"].value_counts()
ax4.pie(tier_counts, labels=tier_counts.index,
        colors=[ACCENT3, ACCENT2, ACCENT1, NETFLIX_RED],
        wedgeprops=dict(width=0.5, edgecolor=NETFLIX_DARK),
        textprops={"color": WHITE, "fontsize": 9},
        autopct="%1.0f%%", startangle=90)
ax4.set_title("Rating Tiers", color=WHITE, fontsize=13)

save_fig("12_summary_dashboard.png")

print("\n[DONE] All 12 charts generated in screenshots/")
