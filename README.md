# Data Analysis & Engineering Pipeline

Assignment 1: Module 2 notebook and data pipeline.

**Note:** The dataset is synthetic and was generated with Python for this assignment (1,000 customers).

## Repository Files

- `01_data_analysis.ipynb`: data cleaning and analysis notebook
- `pipeline.py`: data pipeline script (generate, clean, analyze)
- `sales_data_clean.csv`: cleaned dataset

## Pipeline Steps

1. Generate the data (1,000 rows, 5 columns)
2. Clean the data (check missing values and duplicates)
3. Analyze order value by group

## Key Findings

**Finding 1: Customer type**
Repeat customers (n = 393) had an average order value of Rs. 5,668, compared to Rs. 4,127 for New customers (n = 607). Repeat customers spent 37.3% more (a difference of Rs. 1,541).

**Finding 2: City**
Average order value was almost the same across cities: Lahore (n = 331) Rs. 4,769, Karachi (n = 328) Rs. 4,765, and Islamabad (n = 341) Rs. 4,666. The gap between highest and lowest is only Rs. 103 (2.2%), so city has little effect on order value.

**Finding 3: Gender**
Male customers (n = 490) had an average order value of Rs. 4,905, compared to Rs. 4,567 for Female customers (n = 510). Male customers spent 7.4% more (a difference of Rs. 338).

## How to Run

```
pip install pandas numpy
python pipeline.py
```
