# Data Profiler

A small, reusable Python module to inspect and profile datasets before cleaning and analysis.

## Problem Statement

Before analysing data, we first need to inspect and profile it: check its size, data types, missing values, duplicates and other quality problems. With multiple files, doing this by hand is hectic and means rewriting the same code again and again.

Data Profiler solves this. Read a file, call one function, and get a structured report, which saves time and repeated code.

## Features

- Reads CSV, JSON, Excel (`.xlsx`) and XML files with one function
- Produces a report in three sections:

| Section | What it shows |
|---|---|
| Dataset Overview | Shape, column names, data types, first 8 rows |
| Completeness, Duplicates & Statistics | Missing values, unique counts, duplicate rows, numeric summary |
| Data Quality Checks | Top text values, disguised missing values, spacing and case issues, numbers or dates stored as text, constant and ID-like columns, outliers, negative values |

## Project Structure

```
data-profiler-small/
├── data/                  # your datasets
├── utils/
│   ├── __init__.py
│   ├── file_reader.py     # read_data()
│   ├── line_print.py      # header() and linebreaker()
│   └── data_profiler.py   # DataProfiler()
├── main.py                # your working file
├── requirements.txt
└── README.md
```

## Installation

Requires Python 3 and pandas 2.0 or later.

```bash
git clone https://github.com/shravanshivane03/data-profiler-small.git
cd data-profiler-small
pip install -r requirements.txt
```

## Usage

Place your file in the `data/` folder, then in `main.py`:

```python
from utils.file_reader import read_data
from utils.data_profiler import DataProfiler

df = read_data("data/sales.csv")
DataProfiler(df)
```

Run it from the project folder:

```bash
python main.py
```

### Profiling multiple files

```python
from pathlib import Path
from utils.file_reader import read_data
from utils.data_profiler import DataProfiler

for file in Path("data").iterdir():
    if file.suffix.lower() in [".csv", ".json", ".xlsx", ".xml"]:
        print(f"\nFile: {file.name}")
        DataProfiler(read_data(str(file)))
```

## Limitations

- The profiler only reports problems. It does not clean or change your data.
- Outliers are flagged with the 1.5 × IQR rule, so review them before removing any.
- Text columns holding lists or nested objects (possible with JSON) may cause errors.
- Files are loaded fully into memory, so very large files may be slow.
