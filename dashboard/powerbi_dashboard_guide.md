# Power BI Dashboard Setup Guide
# Netflix Data Analysis — Interactive Dashboard

## Overview
This guide walks you through building a professional Netflix analytics dashboard
in Power BI Desktop using the cleaned dataset: `data/netflix_cleaned.csv`

---

## Step 1 — Load Data

1. Open Power BI Desktop
2. Click **Home → Get Data → Text/CSV**
3. Browse to `data/netflix_cleaned.csv` and click **Open**
4. In the preview window click **Transform Data** to open Power Query Editor

---

## Step 2 — Power Query Transformations

In Power Query Editor:

1. Verify data types:
   - `release_year`    → Whole Number
   - `viewer_rating`   → Decimal Number
   - `popularity_score` → Decimal Number
   - `year_added`      → Whole Number
   - `month_added`     → Whole Number

2. Click **Close & Apply**

---

## Step 3 — Create Measures (DAX)

Open the **Data** view and create these measures in a new table called `_Measures`:

```dax
-- Total Titles
Total Titles = COUNTROWS(netflix_cleaned)

-- Total Movies
Total Movies = CALCULATE(COUNTROWS(netflix_cleaned), netflix_cleaned[type] = "Movie")

-- Total TV Shows
Total TV Shows = CALCULATE(COUNTROWS(netflix_cleaned), netflix_cleaned[type] = "TV Show")

-- Average Viewer Rating
Avg Viewer Rating = AVERAGE(netflix_cleaned[viewer_rating])

-- Average Popularity Score
Avg Popularity = AVERAGE(netflix_cleaned[popularity_score])

-- % Movies
% Movies = DIVIDE([Total Movies], [Total Titles], 0)

-- % TV Shows
% TV Shows = DIVIDE([Total TV Shows], [Total Titles], 0)

-- High Rated Titles (>=7.5)
High Rated Titles = CALCULATE(
    COUNTROWS(netflix_cleaned),
    netflix_cleaned[viewer_rating] >= 7.5
)

-- Top Genre
Top Genre = 
TOPN(1,
    SUMMARIZE(netflix_cleaned, netflix_cleaned[genre], "Count", COUNTROWS(netflix_cleaned)),
    [Count], DESC
)
```

---

## Step 4 — Dashboard Layout

### Page 1 — Executive Overview

**Theme**: Dark Netflix-inspired (Background: #141414, Accent: #E50914)

#### KPI Cards (top row)
| Card | Measure | Icon |
|------|---------|------|
| Total Titles | `[Total Titles]` | 🎬 |
| Total Movies | `[Total Movies]` | 🎥 |
| Total TV Shows | `[Total TV Shows]` | 📺 |
| Avg Viewer Rating | `[Avg Viewer Rating]` | ⭐ |

Steps:
- Insert → Card visual
- Drag measure to **Fields**
- Format: Font size 28, Bold, Color #E50914 for value
- Label: 14pt, #AAAAAA

#### Main Charts

**Chart A — Genre Distribution (Horizontal Bar)**
- Visual: Clustered Bar Chart
- Y-Axis: `genre`
- X-Axis: Count of `show_id`
- Sort: Descending
- Color: #E50914 for bars
- Title: "Top Genres by Number of Titles"
- Filter: Show top 10 genres

**Chart B — Yearly Content Growth (Line Chart)**
- Visual: Line Chart
- X-Axis: `release_year`
- Y-Axis: Count of `show_id`
- Legend: `type` (Movie / TV Show)
- Color: Movie = #E50914, TV Show = #00B4D8
- Title: "Content Growth Over Years"
- X-axis range: 2000 to 2023

**Chart C — Movies vs TV Shows (Donut Chart)**
- Visual: Donut Chart
- Legend: `type`
- Values: Count of `show_id`
- Colors: Movie = #E50914, TV Show = #00B4D8
- Title: "Content Type Split"
- Inner radius: 50%

**Chart D — Country Map (Map or Filled Map)**
- Visual: Map or Shape Map
- Location: `country`
- Size: Count of `show_id`
- Title: "Content Production by Country"

---

### Page 2 — Ratings & Viewer Analysis

**Chart E — Viewer Rating Distribution (Histogram)**
- Visual: Column Chart
- X-Axis: `viewer_rating` (binned 0.5 steps)
- Y-Axis: Count
- Color gradient: Low=grey, High=#E50914
- Add average line annotation
- Title: "Viewer Rating Distribution"

**Chart F — Avg Rating by Genre (Bar Chart)**
- Visual: Bar Chart
- Y-Axis: `genre`
- X-Axis: Average of `viewer_rating`
- Color: Conditional formatting by rating value
- Title: "Average Viewer Rating by Genre"

**Chart G — Rating Category Breakdown (Stacked Bar)**
- Visual: Stacked Bar Chart
- X-Axis: `rating_category`
- Y-Axis: Count of `show_id`
- Legend: `type`
- Colors: Movie = #E50914, TV Show = #00B4D8
- Title: "Audience Rating Categories"

**Chart H — Popularity vs Viewer Rating (Scatter)**
- Visual: Scatter Chart
- X-Axis: `viewer_rating`
- Y-Axis: `popularity_score`
- Details: `title`
- Color: `genre`
- Title: "Popularity vs Viewer Rating Correlation"

---

### Page 3 — Country & Trend Analysis

**Chart I — Top Countries (Treemap)**
- Visual: Treemap
- Group: `country`
- Values: Count of `show_id`
- Colors: Gradient from light to #E50914
- Title: "Content Distribution by Country"

**Chart J — Genre Trend Over Years (Area Chart)**
- Visual: Area Chart
- X-Axis: `release_year`
- Y-Axis: Count of `show_id`
- Legend: `genre` (top 5 genres)
- Title: "Genre Trends Over Time"

**Chart K — Monthly Content Added (Column Chart)**
- Visual: Column Chart
- X-Axis: `month_name_added`
- Y-Axis: Count of `show_id`
- Color: Highest month = #E50914
- Title: "Monthly Content Additions"

---

## Step 5 — Slicers / Filters

Add these slicers to all pages (sync across pages):

1. **Genre Slicer**
   - Field: `genre`
   - Style: Dropdown
   - Position: Left panel

2. **Country Slicer**
   - Field: `country`
   - Style: Dropdown

3. **Release Year Slicer**
   - Field: `release_year`
   - Style: Between (slider)
   - Range: 2000–2023

4. **Content Rating Slicer**
   - Field: `rating`
   - Style: List

5. **Type Slicer**
   - Field: `type`
   - Style: Buttons (Movie / TV Show / All)

**To sync slicers:**
View → Sync Slicers → select all pages

---

## Step 6 — Formatting & Theming

### Color Palette
```
Primary Red    : #E50914
Dark Background: #141414
Panel BG       : #1C1C1C
Accent Blue    : #00B4D8
Accent Green   : #06D6A0
Accent Yellow  : #F5C518
Text Light     : #FFFFFF
Text Muted     : #AAAAAA
```

### Theme JSON (import via View → Themes → Browse)
```json
{
  "name": "Netflix Dark",
  "dataColors": ["#E50914","#00B4D8","#06D6A0","#F5C518","#FF6B6B","#C77DFF","#FF9F1C","#2EC4B6"],
  "background": "#141414",
  "foreground": "#FFFFFF",
  "tableAccent": "#E50914"
}
```

### Canvas Background
- Format → Canvas Background → Color: #141414

### Visual Backgrounds
- Format each visual → Background → Color: #1C1C1C, Transparency: 0%
- Border: Color #333333, Rounded corners: 8px

---

## Step 7 — Navigation Buttons

Add page navigation buttons:
- Insert → Buttons → Navigator
- Style: filled, color #E50914
- Pages: Overview | Ratings | Countries & Trends

---

## Step 8 — Export

- File → Export → Export to PDF (for portfolio screenshots)
- File → Publish → Publish to Power BI Service (for online sharing)
- Share the workspace link in your resume/portfolio

---

## Tips for Resume-Level Quality

✅ Use a consistent dark theme throughout  
✅ Add a logo or branding header bar  
✅ Every chart has a clear, descriptive title  
✅ KPI cards are the first thing visible  
✅ Slicers are clearly labeled  
✅ Add a text box with key insight callouts  
✅ Use bookmarks for "story" navigation  
✅ Add tooltips with extra context on hover  
