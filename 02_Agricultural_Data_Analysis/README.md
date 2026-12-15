# Project 2: Agricultural Data Analysis

**Author:** Muhammad Abduljeleel Shinaola  
**Tools:** Python 3, pandas, CSV  
**Project type:** Independent demonstration

## Objective

Explore how output, revenue, costs, profit and profit margin vary across a small illustrative sample of maize, cassava and rice farms.

## Dataset

`sample_farm_data.csv` contains 10 illustrative farm records. All values are synthetic and created for practice. They must not be presented as real survey findings.

## Analysis

The script:

1. Loads the CSV dataset using pandas.
2. Checks that required columns are present and that numeric fields contain valid, non-negative values.
3. Calculates total output as area multiplied by yield per hectare.
4. Calculates profit as revenue minus cost.
5. Calculates profit margin as profit divided by revenue, multiplied by 100.
6. Groups observations by crop and calculates descriptive averages.

## Requirements and instructions

Install pandas:

```bash
python -m pip install pandas
```

Run the script from this folder:

```bash
python analyse_farms.py
```

The script locates its CSV file relative to its own location, so it can also be launched from another working directory.

## Key interpretation

The crop with the highest average profit margin in this sample is not necessarily the most profitable crop in Nigeria. The dataset is small and synthetic. It demonstrates data-handling techniques but cannot support claims about actual crop profitability. Real recommendations require representative data, consistent units, production cycles, input costs and market prices.

## Files

- `sample_farm_data.csv`: synthetic practice dataset.
- `analyse_farms.py`: data validation, calculations and summary analysis.
- `test_analyse_farms.py`: automated tests for core calculations and validation.

Run the tests from this folder with:

```bash
python -m unittest -v
```
