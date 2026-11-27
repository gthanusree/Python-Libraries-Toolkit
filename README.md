# Python Libraries Toolkit

A beginner-friendly collection of 15 Python library and standard-tool examples. Each script explains what the tool is useful for and demonstrates a small practical task.

## Contents

| File | Library / tool | What it demonstrates |
|---|---|---|
| `01_numpy.py` | NumPy | Arrays and numerical calculations |
| `02_pandas.py` | Pandas | DataFrames and basic analysis |
| `03_matplotlib.py` | Matplotlib | Creating and saving a line chart |
| `04_scikit_learn.py` | Scikit-learn | Training a simple linear regression model |
| `05_requests.py` | Requests | Making an HTTP GET request |
| `06_beautifulsoup.py` | Beautiful Soup | Parsing HTML |
| `07_opencv.py` | OpenCV | Basic image processing |
| `08_pillow.py` | Pillow | Creating and resizing an image |
| `09_json.py` | JSON | Serialising and reading structured data |
| `10_csv.py` | CSV | Writing and reading tabular data |
| `11_sqlite3.py` | SQLite3 | Creating and querying a small database |
| `12_math.py` | Math | Common mathematical operations |
| `13_random.py` | Random | Reproducible random values and sampling |
| `14_datetime.py` | Datetime | Formatting dates and calculating future dates |
| `15_collections.py` | Collections | Counting and grouping data |

## Requirements

Python 3.9 or newer is recommended.

Install the third-party packages used in this toolkit:

```bash
python -m pip install numpy pandas matplotlib scikit-learn requests beautifulsoup4 opencv-python pillow
```

The `json`, `csv`, `sqlite3`, `math`, `random`, `datetime`, and `collections` modules are part of Python's standard library and do not need separate installation.

## Run an example

Open a terminal in this folder and run any script, for example:

```bash
python 01_numpy.py
python 04_scikit_learn.py
python 11_sqlite3.py
```

Some examples create output files in the current folder, such as `monthly_visitors.png`, `sample_thumbnail.png`, and `scores.csv`.

## Notes

- The Requests example contacts the public GitHub API, so it needs an internet connection.
- The other examples use small built-in sample data and do not require downloading datasets.
- These examples are for learning and demonstration; they are intentionally kept small and readable.
