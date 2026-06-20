# Data Dashboard API

A FastAPI service that analyzes any CSV file in memory and returns statistics, correlations, and charts as JSON — no database, no files saved to disk.

Upload a CSV. Get back row/column counts, missing value breakdowns, numeric stats, categorical breakdowns, the strongest correlations in the data, and three chart types — all in a single response.

## What it does

- Accepts any CSV via file upload — works on any dataset, not just one schema
- Parses and analyzes the file entirely in memory using Pandas
- Automatically detects and excludes ID-like columns (e.g. `PassengerId`) from stats, so they don't pollute the output
- Automatically separates numeric columns from categorical (text) columns
- Computes the 5 strongest correlations in the dataset, ranked by magnitude regardless of direction
- Generates a histogram for every numeric column, a bar chart for every meaningful categorical column, and a correlation heatmap — all encoded as base64 PNGs inside the JSON response
- Returns a clean `400` error with a helpful message if a non-CSV file is uploaded, instead of crashing

## Endpoints

### `POST /analyze`
Upload a CSV file. Returns a JSON object containing:

| Field | Description |
|---|---|
| `columns` | List of all column names |
| `shape` | `[rows, columns]` |
| `missing_values` | Count of missing values per column |
| `data_types` | Data type of each column |
| `numeric_stats` | Mean, median, std, min, max for each numeric column (ID columns excluded) |
| `categorical_stats` | Top 5 most frequent values for each categorical column |
| `correlation` | Full correlation matrix between numeric columns |
| `top_correlations` | The 5 strongest column relationships, sorted by absolute strength |
| `histograms` | Base64-encoded histogram PNG for each numeric column |
| `bar_charts` | Base64-encoded bar chart PNG for each categorical column with fewer than 20 unique values |
| `heatmaps` | Base64-encoded correlation heatmap PNG |

### `GET /health`
Returns `{"status": "ok"}` — a lightweight check to confirm the server is running.

## Project structure

```
data-dashboard-api/
├── main.py          # FastAPI routes — receives uploads, calls the analyzer, returns JSON
├── analyzer.py       # All analysis logic — stats, correlation, chart generation
├── requirements.txt  # Exact dependency versions
└── .gitignore
```

`main.py` only handles the web layer: receiving the file and returning the response. All the actual data analysis — the loops, the stats, the chart generation — lives in `analyzer.py`, kept separate from the API logic.

## Setup

```bash
# clone the repo
git clone https://github.com/akshu88/data-dashboard-api.git
cd data-dashboard-api

# create and activate a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

# install dependencies
pip install -r requirements.txt

# run the server
uvicorn main:app --reload
```

The API will be running at `http://127.0.0.1:8000`. Visit `http://127.0.0.1:8000/docs` for the interactive Swagger UI, where you can upload a CSV directly and see the response.

## Example

Tested against the [Titanic dataset](https://www.kaggle.com/datasets/yasserh/titanic-dataset) (891 rows, 12 columns). The API correctly:
- Excluded `PassengerId` and `Name` from stats as ID-like columns
- Identified `Age`, `Cabin`, and `Embarked` as columns with missing values
- Found `Pclass`/`Fare` (-0.55) as the strongest correlation in the dataset
- Generated 6 histograms, 2 bar charts (`Sex`, `Embarked` — `Ticket` and `Cabin` were excluded as too high-cardinality to chart meaningfully), and 1 correlation heatmap

## Tech stack

FastAPI, Pandas, Matplotlib, Seaborn
