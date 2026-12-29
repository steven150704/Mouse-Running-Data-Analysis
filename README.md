# Mouse Wheel Running — Circadian Activity Analysis

An exploratory analysis of voluntary wheel-running activity recorded across ten mice. The goal was to examine what the activity data could show about daily patterns, circadian rhythms, and differences between individual recording channels, without assuming known phenotypes or predefined behavioral groups.

The analysis uses Python to clean and summarize the recordings, fit circadian models, compare activity profiles, and visualize patterns over time. The ten channels are treated as individual activity records; phenotype information was not available for interpretation.

## Selected Visualizations

### Cosinor fits

Observed mean hourly activity and fitted single-component cosine curves for each channel.

![Cosinor fits for ten mouse activity channels](images/cosinor_fits.png)

### PCA of activity profiles

An exploratory comparison of channels using standardized activity features. The first two principal components explain 91.5% of the variance in the features included in this analysis. The plot is descriptive and should not be interpreted as evidence of established behavioral or phenotypic groups.

![PCA scores and feature loadings for activity profiles](images/pca_profiles.png)

### Example actogram

A double-plotted actogram for Channel 1, showing the distribution of activity across study days. Shading represents the light schedule used in the notebook.

![Double-plotted actogram for Channel 1](images/actogram_channel_1.png)

---

## Repository Contents

| File | Description |
|------|-------------|
| `circadian_analysis.ipynb` | Main analysis notebook — data cleaning, pivot tables, modeling, and visualization |
| `raw_data_processing/separate_channels.ipynb` | Separates the original dated Excel exports into individual channel sheets |
| `raw_data_processing/agg.py` | Merges channel-separated workbooks into `combined_channels.xlsx` |
| `images/` | Selected figures exported from the notebook for the README |

## Data Availability and Preparation

The raw per-day Excel exports and the generated `combined_channels.xlsx` workbook are not included in this repository. The workbook is an input required by the analysis notebook.

### Preprocessing Pipeline

```mermaid
flowchart TD
    A[Original dated Excel exports] --> B[separate_channels.ipynb]
    B --> C[Channel-separated workbooks]
    C --> D[agg.py]
    D --> E[combined_channels.xlsx]
    E --> F[circadian_analysis.ipynb]
    F --> G[Statistical analysis and visualizations]
```

To recreate the combined workbook:

1. Place the original dated Excel exports in the repository root.
2. Run `raw_data_processing/separate_channels.ipynb` from the repository root or the preprocessing directory. It writes the channel-separated workbooks to the repository root.
3. From the repository root, run `python raw_data_processing/agg.py`. The script reads the `Channel_1` through `Channel_10` sheets from the intermediate workbooks and writes `combined_channels.xlsx` to the repository root.
4. Open `circadian_analysis.ipynb` from the repository root to run the analysis.

The original exports, intermediate workbooks, and combined workbook are kept locally and are not distributed in this repository.

The notebook then adds two derived sheets to the workbook:
- `pv_daily` — Daily total wheel counts per channel
- `pv_hourly` — Hourly total wheel counts per channel

Each channel sheet contains the columns `Int`, `Ch`, `Date`, `Time`, `Wheel (counts)`, and `Wheel Accum (counts)`.

---

## Notebook Overview (`circadian_analysis.ipynb`)

### 1. Data Loading & Cleaning
- Reads all channel sheets from the Excel file and concatenates them into a single DataFrame.
- Drops empty trailing rows, casts channel numbers back to `int`, and parses `Date`/`Time` into a combined `datetime` column.

### 2. Activity Summaries
- **Daily pivot** — total wheel counts per channel per calendar date.
- **Hourly pivot** — total wheel counts per channel per hour of day (0 = midnight, 23 = 11 PM).
- Both tables are saved back to `combined_channels.xlsx` as new sheets.

### 3. Circadian Modeling
- Fits a single-component cosinor curve to each channel's mean hourly activity profile.
- Extracts three parameters per channel:
  - **MESOR** — mean activity level (midline of the wave).
  - **Amplitude** — magnitude of the fitted rhythm.
  - **Acrophase** — timing of the fitted peak.
- Reports R² goodness-of-fit and plots observed versus fitted curves.
- Uses cyclic logistic regression to model the probability of a channel recording any activity at each hour. Hour is encoded with sine and cosine features so that 11 PM and midnight are treated as adjacent. Balanced accuracy is calculated on the same observations used to fit each model, so these values are descriptive, in-sample results rather than independent estimates of predictive performance.

### 4. Exploratory Activity-Profile Comparison
- Builds a feature set for each channel using total running volume, dark/light activity ratio, day-to-day coefficient of variation, peak activity hour, mean bout length, and number of bouts.
- Standardizes the features and uses PCA to visualize similarities and differences among the ten channels.
- The PCA is exploratory and descriptive. No phenotype labels or independent group definitions were available, so apparent proximity or separation in the plot should not be interpreted as established biological subtypes.

### 5. Zero-Activity Date Comparison
- Identifies dates when all ten channels have zero recorded activity and excludes those dates for a comparison analysis.
- Re-runs the cosinor, cyclic logistic regression, and PCA analyses on the filtered dataset.
- Compares parameter estimates and model results before and after filtering. The zero-activity dates are treated as potential recording artifacts; the analysis does not establish their cause.

### 6. Actograms
- Plots a double-plotted actogram for each channel showing activity across the study days.
- Dark-phase shading is based on the light schedule specified in the notebook (lights off at 19:00, lights on at 07:00).

### 7. Correlation Heatmap
- Computes pairwise Pearson correlations of daily activity totals across the ten channels.
- Visualizes the correlations in an annotated heatmap to describe how channel activity patterns covary. Correlation alone does not establish shared environmental causes.

---

## Requirements

```
pandas
numpy
scipy
scikit-learn
matplotlib
seaborn
openpyxl
```

Install with:

```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn openpyxl
```

---

## Usage

1. Recreate or obtain `combined_channels.xlsx` as described in [Data Availability and Preparation](#data-availability-and-preparation), then place it in the same directory as `circadian_analysis.ipynb`.
2. Open the notebook and run all cells in order.
3. Pivot table sheets (`pv_daily`, `pv_hourly`) will be written back to the Excel file.
4. Plots render inline in the notebook; the selected figures in `images/` are exported copies for the README.

The artifact-removal section splits data at `2022-01-14`. Adjust this cutoff date and the vivarium light schedule (`lights_off=19`, `lights_on=7`) to match the experimental setup before re-running the models.
