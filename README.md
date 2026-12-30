# Mouse Wheel Running: Circadian Activity Analysis

An exploratory analysis of voluntary wheel-running activity recorded across ten mice. The goal was to examine what the activity data could show about daily patterns, circadian rhythms, and differences between individual recording channels, without assuming known phenotypes or predefined behavioral groups.

The analysis uses Python to clean and summarize the recordings, fit circadian models, compare activity profiles, and visualize patterns over time. The ten channels are treated as individual activity records; phenotype information was not available for interpretation.

## Selected Visualizations

### Cosinor fits

Observed mean wheel counts per five-minute interval, grouped by clock hour, and fitted single-component cosine curves for each channel. The original dataset includes the zero-activity dates.

![Cosinor fits for ten mouse activity channels](images/cosinor_fits.png)

### PCA of activity profiles

An exploratory comparison of channels using standardized activity features from the original dataset (including zero-activity dates). The first two principal components explain a combined 91.5% of the variance in the features included in this analysis. The plot is descriptive and should not be interpreted as evidence of established behavioral or phenotypic groups.

![PCA scores and feature loadings for activity profiles](images/pca_profiles.png)

### Example actogram

A 24-hour actogram for Channel 1 after excluding zero-activity dates. Each row represents one retained study day; the hourly bars are scaled to that day's maximum. Shading indicates the assumed dark phase (19:00–07:00).

![24-hour actogram for Channel 1 after excluding zero-activity dates](images/actogram_channel_1.png)

---

## Repository Contents

| File | Description |
|------|-------------|
| `circadian_analysis.ipynb` | Main analysis notebook: data cleaning, pivot tables, modeling, and visualization |
| `raw_data_processing/separate_channels.ipynb` | Separates the dated Excel copies of the original CSV exports into individual channel sheets |
| `raw_data_processing/agg.py` | Merges channel-separated workbooks into `data/combined_channels.xlsx` |
| `data/` | Raw CSV exports, converted Excel inputs, channel-separated intermediates, combined workbook, and synthetic examples |
| `images/` | Selected figures exported from the notebook for the README |
| `requirements.txt` | Python dependencies for preprocessing and analysis |
| `.gitignore` | Excludes raw and generated data while allowing the synthetic examples |

## Data Availability and Preparation

### Data Collection

Voluntary wheel-running activity was recorded across ten mouse recording channels at nominal five-minute intervals. The combined dataset contains 144,170 observations (14,417 per channel) before zero-activity date filtering. The recordings were exported on four collection dates: December 8, December 10, and December 28, 2021, and January 20, 2022 (study days 1, 3, 20, and 44, respectively). These dates identify the exports, not four isolated days of activity. The instrument exported CSV files containing timestamped wheel counts and cumulative wheel counts, with records from multiple channels in each export. The CSVs were converted to Excel workbooks for convenient inspection; those Excel copies are the inputs to the preprocessing notebook.

**Wheel-count measurements:** Each observation represents the number of wheel revolutions recorded during a nominal five-minute interval. The `Wheel (counts)` column represents the number of revolutions during an individual recording interval, while `Wheel Accum (counts)` represents the cumulative number of revolutions. For example, an interval count of 5 means that the wheel turned five times during that interval. All analyses use interval counts rather than cumulative counts.

The original CSV exports, their Excel copies, and actual generated workbooks are not included in this repository. Keep them locally in `data/`. The only data files tracked on GitHub are the small, synthetic examples below.

### Preprocessing Pipeline

```mermaid
flowchart TD
    R[data/raw/csv/ - original dated CSV exports] --> A[data/raw/xlsx/ - converted Excel workbooks]
    A --> B[separate_channels.ipynb]
    B --> C[data/channel_seperated/ - channel-separated workbooks]
    C --> D[agg.py]
    D --> E[data/combined_channels.xlsx]
    E --> F[circadian_analysis.ipynb]
    F --> G[Statistical analysis and visualizations]
```

**Step 1: Separate recording channels (`raw_data_processing/separate_channels.ipynb`)**

- Read the four dated Excel copies from `data/raw/xlsx/`, skipping the first 26 rows of export metadata.
- Group the records in each export by channel number (`Ch`).
- Split the original timestamp into separate `Date` and `Time` columns.
- Write one intermediate workbook per export to `data/channel_seperated/`, with a separate sheet for each recording channel (`Channel_1` through `Channel_10`).

**Step 2: Combine and organize recordings (`raw_data_processing/agg.py`)**

- Read only the channel-separated intermediate workbooks from `data/channel_seperated/` and check that each contains the expected ten channel sheets and six columns per sheet.
- Standardize date formatting and concatenate the records belonging to the same channel across the four exports.
- Sort each channel's records chronologically using the combined date and time.
- Save the ten consolidated channel sheets in a single workbook, `data/combined_channels.xlsx`.

These preprocessing steps organize the recorded data without performing the statistical modeling or zero-activity date filtering, which take place in the main analysis notebook.

**Step 3: Begin the main analysis (`circadian_analysis.ipynb`)**

The combined workbook is the input to the main notebook, where activity summaries, statistical models, and visualizations are generated.

To reproduce the preprocessing locally, open each original CSV and save it as an Excel workbook (`.xlsx`), preserving the 26 metadata rows and the five named data columns shown in the example below. The unused trailing CSV delimiter does not belong in the Excel table. Ensure the `Time` column is stored as Excel timestamps. Store original CSVs in `data/raw/csv/`. Place the four converted workbooks in `data/raw/xlsx/` using the filenames shown below (or update the input filenames in the preprocessing notebook for a different dataset). Check that the preprocessing code uses the reorganized input and output paths (adjust them locally if needed). Run `raw_data_processing/separate_channels.ipynb` from the repository root or preprocessing directory, then run the following command from the repository root:

```bash
python raw_data_processing/agg.py
```

The intermediate workbooks belong in `data/channel_seperated/` and the final combined workbook in `data/`. Open `circadian_analysis.ipynb` from the repository root after preprocessing is complete. The expected local layout is:

```text
data/
├── raw/
│   ├── csv/                           # original exports (local only)
│   │   ├── day1.12.8.21.csv
│   │   ├── day3.12.10.21.csv
│   │   ├── day20.12.28.21.csv
│   │   └── day44.1.20.22.csv
│   └── xlsx/                          # converted exports (local only)
│       ├── day1.12.8.21.xlsx
│       ├── day3.12.10.21.xlsx
│       ├── day20.12.28.21.xlsx
│       └── day44.1.20.22.xlsx
├── channel_seperated/                 # generated in step 1 (local only)
│   ├── day_1_channels_seperated.xlsx
│   ├── day_3_channels_seperated.xlsx
│   ├── day_20_channels_seperated.xlsx
│   └── day_44_channels_seperated.xlsx
├── combined_channels.xlsx             # generated in step 2 (local only)
└── examples/                          # tracked synthetic format examples
    ├── sample_export.csv
    ├── sample_export.xlsx
    └── sample_combined_channels.xlsx
```

The raw CSV, converted Excel and channel-separated directories contain only empty `.gitkeep` placeholders on GitHub. The `.gitignore` excludes CSV and Excel data throughout the repository except for the three explicitly named examples.

The notebook then adds two derived sheets to the workbook:
- `pv_daily` — Daily total wheel counts per channel
- `pv_hourly` — Hourly total wheel counts per channel

Each channel sheet contains the columns `Int`, `Ch`, `Date`, `Time`, `Wheel (counts)`, and `Wheel Accum (counts)`.

### Sample Data Formats

The three examples use the same fabricated dates, interval IDs and wheel counts, with the column names, timestamp formats and workbook structure modeled on the original CSV exports, converted Excel inputs and combined workbook. No experimental rows or original export metadata are included.

- [Sample original CSV export](data/examples/sample_export.csv): represents a file in `data/raw/csv/` before conversion: the original instrument format, with 26 placeholder metadata rows, the header on row 27, a combined timestamp column, an unused trailing field, and 30 synthetic observations.
- [Sample converted export](data/examples/sample_export.xlsx): represents a file in `data/raw/xlsx/` after CSV-to-Excel conversion and before channel separation; contains 26 placeholder metadata rows, the header on row 27 and 30 synthetic records (three five-minute intervals across ten channels).
- [Sample combined workbook](data/examples/sample_combined_channels.xlsx): represents `data/combined_channels.xlsx`, the output of aggregation and input to the main analysis notebook; contains the same synthetic records organized into `Channel_1`–`Channel_10`, with the timestamp split into `Date` and `Time`. Each channel has three observations.

There is no separate example file for `data/channel_seperated/`; the combined example illustrates the same per-channel sheet structure, but represents the final consolidated workbook rather than a single dated intermediate export.

**Before preprocessing (converted Excel input, selected synthetic rows):**

| Int | Ch | Time | Wheel (counts) | Wheel Accum (counts) |
|---:|---:|---|---:|---:|
| 1 | 1 | 01/01/2000 00:00:00 | 2 | 2 |
| 1 | 2 | 01/01/2000 00:00:00 | 3 | 3 |
| 2 | 1 | 01/01/2000 00:05:00 | 0 | 2 |
| 3 | 1 | 01/01/2000 00:10:00 | 4 | 6 |

**After preprocessing (`Channel_1` sheet):**

| Int | Ch | Date | Time | Wheel (counts) | Wheel Accum (counts) |
|---:|---:|---|---|---:|---:|
| 1 | 1 | 01/01/2000 | 00:00:00 | 2 | 2 |
| 2 | 1 | 01/01/2000 | 00:05:00 | 0 | 2 |
| 3 | 1 | 01/01/2000 | 00:10:00 | 4 | 6 |

These examples illustrate the file transformation only. They are isolated in `data/examples/` and are not read automatically by the preprocessing or analysis code. They are too small to reproduce the statistical analyses and figures, which require the full original recordings.

---

## Notebook Overview (`circadian_analysis.ipynb`)

### 1. Data Loading & Cleaning
- Reads all channel sheets from the Excel file and concatenates them into a single DataFrame.
- Drops empty trailing rows, casts channel numbers back to `int`, and parses `Date`/`Time` into a combined `datetime` column.

### 2. Activity Summaries
- **Daily pivot** — total wheel counts per channel per calendar date.
- **Hourly pivot** — total wheel counts per channel per clock hour, aggregated across all dates (0 = midnight, 23 = 11 PM).
- Both tables are saved back to `data/combined_channels.xlsx` as new sheets.

### 3. Circadian Modeling
- Fits a single-component cosinor curve to each channel's mean five-minute wheel counts grouped by clock hour.
- Extracts three parameters per channel:
  - **MESOR** — mean activity level (midline of the wave).
  - **Amplitude** — magnitude of the fitted rhythm.
  - **Acrophase** — timing of the fitted peak.
- Reports R² goodness-of-fit and plots observed versus fitted curves.
- Uses cyclic logistic regression to model the probability of any activity for a given channel, calendar date, and clock hour. An hour is classified as active if its total wheel count is greater than zero. Hour is encoded with sine and cosine features so that 11 PM and midnight are treated as adjacent. Balanced accuracy is calculated on the same observations used to fit each model, so these values are descriptive, in-sample results rather than independent estimates of predictive performance.

### 4. Exploratory Activity-Profile Comparison
Six features are calculated for each recording channel:

- Total wheel revolutions.
- Dark-to-light activity ratio.
- Day-to-day coefficient of variation.
- Peak activity hour.
- Mean length of consecutive active intervals.
- Number of sequences of consecutive active intervals.

An interval is classified as active when at least one wheel revolution is recorded. Consecutive active intervals are grouped into sequences, with a zero-count interval or a recording gap greater than 7.5 minutes marking the end of a sequence. Mean sequence length is expressed in the number of active intervals. These features characterize patterns of voluntary wheel activity rather than the duration of continuous exercise. They correspond to `mean_bout_length` and `n_bouts` in the notebook.

The features are standardized before PCA to visualize similarities and differences among the ten channels. The PCA is exploratory and descriptive. No phenotype labels or independent group definitions were available, so apparent proximity or separation in the plot should not be interpreted as established biological subtypes.

### 5. Zero-Activity Date Comparison
- Identifies dates when all ten channels have zero recorded activity and excludes those dates for a sensitivity analysis: January 4, January 19, and January 27, 2022.
- Re-runs the cosinor, cyclic logistic regression, and PCA analyses on the filtered dataset. The first two principal components explain 91.5% of standardized feature variance in the original dataset and 88.6% after filtering.
- Compares parameter estimates and model results before and after filtering. The zero-activity dates are treated as potential recording artifacts; the analysis does not establish their cause.

### 6. Actograms
- Plots a 24-hour actogram for each channel, using the dates retained after excluding all-channel zero-activity dates. Hourly counts are normalized to each day's maximum.
- Dark-phase shading is based on the light schedule specified in the notebook (lights off at 19:00, lights on at 07:00).

### 7. Correlation Heatmap
- Computes pairwise Pearson correlations of daily activity totals across the ten channels using the original dataset, including the zero-activity dates.
- Visualizes the correlations in an annotated heatmap to describe how channel activity patterns covary. Correlation alone does not establish shared environmental causes.

---

## Requirements

Install the Python dependencies from the repository root:

```bash
pip install -r requirements.txt
```

The requirements file includes the libraries needed for preprocessing, statistical analysis, visualization, Excel file handling, and Jupyter notebooks.

---

## Usage

1. Recreate or obtain `combined_channels.xlsx` as described in [Data Availability and Preparation](#data-availability-and-preparation), then place it in `data/`.
2. Launch Jupyter from the repository root:

   ```bash
   jupyter notebook
   ```

   Open `circadian_analysis.ipynb` and run all cells in order.
3. Pivot table sheets (`pv_daily`, `pv_hourly`) will be written back to `data/combined_channels.xlsx`.
4. Plots render inline in the notebook; the selected figures in `images/` are exported copies for the README.

Zero-activity dates are identified automatically across all ten channels. Adjust the assumed light/dark schedule in the modeling features and actogram settings (`lights_off=19`, `lights_on=7`) if using a different experimental setup.
