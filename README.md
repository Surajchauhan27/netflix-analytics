# 🎬 Netflix Content Analytics

<div align="center">

![Netflix](https://img.shields.io/badge/Netflix-E50914?style=for-the-badge&logo=netflix&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Status](https://img.shields.io/badge/Status-Complete-06D6A0?style=for-the-badge)

**A professional end-to-end Data Analytics project analysing Netflix content trends,  
audience preferences, ratings, genres, and viewing patterns to generate business insights.**

[📊 Key Insights](#-key-insights) · [🚀 Quick Start](#-quick-start) · [📈 Visualisations](#-visualisations) · [💼 Business Report](#-business-recommendations)

</div>

---

## 📋 Project Overview

This project demonstrates the **complete data analyst workflow** on a synthetic Netflix dataset:

```
Data Generation → Cleaning → EDA → Statistical Analysis → Visualisation → Power BI Dashboard → Business Recommendations
```

It is designed as a **portfolio-grade project** suitable for Data Analyst, Business Intelligence, and Research Analyst roles.

---

## ❓ Problem Statement

Netflix hosts thousands of titles globally but needs data-driven insights to:

- 🎯 Understand which genres perform best with audiences
- 🌍 Identify content gaps across regions
- 💰 Optimise content investment strategy
- 🤖 Improve viewer recommendation systems
- 📈 Analyse content growth trends over time

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| **Python** | 3.10+ | Core programming language |
| **Pandas** | ≥ 1.5 | Data manipulation & cleaning |
| **NumPy** | ≥ 1.23 | Numerical computations |
| **Matplotlib** | ≥ 3.6 | Data visualisation (12 charts) |
| **SciPy** | ≥ 1.10 | Statistical hypothesis testing |
| **Power BI Desktop** | Latest | Interactive dashboard |

---

## 📁 Project Structure

```
netflix-data-analysis/
│
├── data/
│   ├── generate_dataset.py       # Synthetic dataset generator (5,665 rows)
│   ├── netflix_raw.csv           # Raw dataset with intentional messiness
│   └── netflix_cleaned.csv       # Cleaned dataset (5,500 rows × 22 cols)
│
├── notebooks/
│   ├── 01_data_cleaning.py       # Complete data cleaning pipeline
│   ├── 02_eda_visualizations.py  # 12 Netflix-themed EDA charts
│   └── 03_statistical_analysis.py # T-tests, Pearson correlation, forecasting
│
├── dashboard/
│   └── powerbi_dashboard_guide.md # Step-by-step Power BI build guide + DAX
│
├── screenshots/
│   ├── 01_movies_vs_tvshows.png
│   ├── 02_top_genres.png
│   ├── 03_yearly_content_growth.png
│   ├── 04_country_distribution.png
│   ├── 05_ratings_distribution.png
│   ├── 06_viewer_rating_dist.png
│   ├── 07_avg_rating_by_genre.png
│   ├── 08_popularity_vs_rating.png
│   ├── 09_monthly_content_added.png
│   ├── 10_rating_category_by_type.png
│   ├── 11_genre_rating_heatmap.png
│   └── 12_summary_dashboard.png
│
├── reports/
│   ├── genre_statistics.csv          # Genre-level aggregated stats
│   ├── country_statistics.csv        # Country-level aggregated stats
│   ├── yearly_trend.csv              # Year-over-year growth data
│   └── business_recommendations.md  # Executive report with recommendations
│
├── run_all.py                        # ▶ One-click master runner script
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Git exclusions
└── README.md
```

---

## 📊 Dataset Information

| Attribute | Details |
|-----------|---------|
| Total Rows (raw) | 5,665 (includes ~3% injected duplicates) |
| Total Rows (clean) | 5,500 |
| Total Columns | 22 |
| Date Range | 2000 – 2023 |
| Countries | 20 |
| Genres | 20 |
| Content Types | Movie, TV Show |

### Key Columns

| Column | Type | Description |
|--------|------|-------------|
| `show_id` | str | Unique identifier |
| `title` | str | Content title |
| `type` | str | Movie or TV Show |
| `genre` | str | Content genre |
| `director` | str | Director name (15% missing → imputed) |
| `cast` | str | Main cast members |
| `country` | str | Production country |
| `release_year` | int | Year of release |
| `duration` | str | Runtime (min) or seasons |
| `rating` | str | Audience rating (PG, R, TV-MA, etc.) |
| `viewer_rating` | float | Viewer score 1–10 |
| `popularity_score` | float | Platform popularity 1–100 |
| `year_added` | int | Year added to Netflix |
| `month_added` | int | Month added to Netflix |
| `rating_category` | str | Kids / Family / Teen / Adult / Unrated |
| `rating_tier` | str | Excellent / Good / Average / Poor |
| `content_age` | int | Age of content in years |

---

## 🧹 Data Cleaning Process

The pipeline in [`notebooks/01_data_cleaning.py`](notebooks/01_data_cleaning.py) performs 9 steps:

| Step | Action | Detail |
|------|--------|--------|
| 1 | **Duplicate Removal** | 165 duplicate records removed |
| 2 | **Missing: Director** | Filled with "Unknown Director" |
| 3 | **Missing: Rating** | Filled with mode value |
| 4 | **Missing: Viewer Rating** | Filled with genre-wise median |
| 5 | **Missing: Date Added** | Derived from release year |
| 6 | **Date Formatting** | Parsed to datetime, extracted year/month/month_name |
| 7 | **Genre Standardisation** | Mapped variants to 20 standard names |
| 8 | **Duration Parsing** | Split into `duration_value`, `duration_unit`, `num_seasons` |
| 9 | **Feature Engineering** | Added `rating_tier`, `rating_category`, `content_age` |

---

## 🔍 Key Insights

### 📌 Content Distribution
- **65% Movies, 35% TV Shows** — film-heavy library
- **United States** produces 30% of all content
- **India** is the 2nd largest producer (14.6%)

### 📌 Genre Performance
- **Documentary** has the highest avg viewer rating (**6.98/10**)
- **Crime** and **Thriller** genres show premium popularity scores
- **Comedy** is the most common genre but ranks middle in ratings

### 📌 Audience Ratings
- **58.4%** of content rated "Good" (6.0 – 7.9)
- **11.6%** rated "Excellent" (≥ 8.0)
- Average viewer rating: **6.54 / 10**

### 📌 Correlation Finding
- **Strong positive correlation (r = 0.681)** between viewer rating and popularity score  
  → Quality content drives organic discovery

### 📌 Growth Trends
- Content growth peaked between **2015 – 2020**
- **Q4 (Oct – Dec)** shows highest content additions — seasonal strategy confirmed

---

## 📈 Visualisations

12 charts generated with a custom Netflix dark theme:

| # | Chart | Key Finding |
|---|-------|------------|
| 01 | Movies vs TV Shows (Donut) | 65 / 35 split |
| 02 | Top 10 Genres (Bar) | Comedy leads volume |
| 03 | Yearly Content Growth (Area + Line) | Peak 2018 – 2020 |
| 04 | Top 10 Countries (Bar) | US dominates at 30% |
| 05 | Ratings Distribution (Bar) | TV-MA most common |
| 06 | Viewer Rating (Histogram) | Near-normal, mean 6.54 |
| 07 | Avg Rating by Genre (Bar) | Documentary tops at 6.98 |
| 08 | Popularity vs Rating (Scatter) | r = 0.68, strong correlation |
| 09 | Monthly Content Added (Bar) | Oct – Dec peak |
| 10 | Rating Category by Type (Grouped Bar) | Adults segment largest |
| 11 | Genre × Rating Heatmap | Documentary × Family = highest |
| 12 | Executive Summary Dashboard (4-panel) | Overview of all KPIs |

All charts are saved to the [`screenshots/`](screenshots/) folder.

---

## 📊 Power BI Dashboard

The dashboard (see [`dashboard/powerbi_dashboard_guide.md`](dashboard/powerbi_dashboard_guide.md)) includes:

### 3 Report Pages
1. **Executive Overview** — KPI cards, genre distribution, yearly growth, donut chart
2. **Ratings & Viewer Analysis** — histogram, scatter plot, avg rating by genre
3. **Country & Trend Analysis** — map/treemap, monthly additions, area chart

### DAX Measures
```dax
Total Titles    = COUNTROWS(netflix_cleaned)
Total Movies    = CALCULATE(COUNTROWS(netflix_cleaned), netflix_cleaned[type] = "Movie")
Avg Viewer Rating = AVERAGE(netflix_cleaned[viewer_rating])
High Rated Titles = CALCULATE(COUNTROWS(netflix_cleaned), netflix_cleaned[viewer_rating] >= 7.5)
```

### Interactive Slicers
Genre · Country · Release Year · Content Rating · Type (Movie / TV Show)

---

## 💼 Business Recommendations

Full report → [`reports/business_recommendations.md`](reports/business_recommendations.md)

| # | Recommendation | Expected Impact |
|---|---------------|----------------|
| 1 | Increase TV Show production to 40–45% | +15% watch time per subscriber |
| 2 | Invest in Documentary & Crime genres | +8% viewer satisfaction score |
| 3 | Expand Kids / Family content pipeline | +20% family subscription retention |
| 4 | Regional hubs: South Korea, France, India | +25% international subscribers |
| 5 | Focus releases in Q4 (Oct – Dec) | Maximum engagement window |
| 6 | Quality over quantity strategy | +12% avg content rating |

---

## 🚀 Quick Start

### 1 — Clone & install

```bash
git clone https://github.com/Surajchauhan27/netflix-analytics.git
cd netflix-analytics
pip install -r requirements.txt
```

### 2 — Run the full pipeline (one command)

```bash
python run_all.py
```

This runs all three analysis scripts in sequence and saves charts + reports.

### 3 — Or run individual steps

```bash
# Data cleaning only
python notebooks/01_data_cleaning.py

# EDA visualisations only
python notebooks/02_eda_visualizations.py

# Statistical analysis only
python notebooks/03_statistical_analysis.py
```

### 4 — Regenerate raw dataset (optional)

```bash
python data/generate_dataset.py
```

### 5 — Open Power BI Dashboard

- Load `data/netflix_cleaned.csv` in Power BI Desktop
- Follow [`dashboard/powerbi_dashboard_guide.md`](dashboard/powerbi_dashboard_guide.md)

---

## 🎓 Skills Demonstrated

| Skill | Script |
|-------|--------|
| Synthetic data generation | `data/generate_dataset.py` |
| Data cleaning & wrangling | `notebooks/01_data_cleaning.py` |
| Exploratory data analysis | `notebooks/02_eda_visualizations.py` |
| Statistical testing (T-test, Pearson) | `notebooks/03_statistical_analysis.py` |
| Custom data visualisation (Matplotlib) | `notebooks/02_eda_visualizations.py` |
| Trend forecasting (linear regression) | `notebooks/03_statistical_analysis.py` |
| Business reporting & storytelling | `reports/business_recommendations.md` |
| BI dashboard design (Power BI + DAX) | `dashboard/powerbi_dashboard_guide.md` |

---

## 🏆 Portfolio Use Cases

This project is ideal for applications to:

- 🎯 Data Analyst (Intern / Junior / Mid-level)
- 🎯 Business Intelligence Analyst
- 🎯 Research Analyst
- 🎯 Data Analytics Graduate Programs
- 🎯 Business Analytics roles

---

## 📄 License

This project uses a **synthetic dataset** generated for educational and portfolio purposes.  
No real Netflix data is used. All content is for learning use only.

---

## 👤 Author

**Surajchauhan27**
📧 surajchauhan22281@gmaill.com
🔗 [LinkedIn](https://linkedin.com/in/Surajchauhan27)
🐙 [GitHub](https://github.com/Surajchauhan27)

---

<div align="center">

⭐ **If you found this project helpful, please give it a star!** ⭐

*Built with ❤️ as a portfolio project demonstrating end-to-end data analytics*

</div>
