# Project 2: Agricultural Data Analysis

**Author:** Muhammad Abduljeleel Shinaola  
**Tools:** Python, pandas, CSV  
**Project type:** Independent demonstration

## Objective

Explore how revenue, costs, output, profit and profit margin vary across a small illustrative sample of maize, cassava and rice farms.

## Dataset

`sample_farm_data.csv` contains 10 illustrative farm records. All values are synthetic and created for practice. They must not be presented as real survey findings.

## Analysis

The script:

1. Loads the CSV dataset using pandas.
2. Calculates total output as area multiplied by yield per hectare.
3. Calculates profit as revenue minus cost.
4. Calculates profit margin as profit divided by revenue, multiplied by 100.
5. Groups observations by crop and calculates descriptive averages.

## Requirements and instructions

Install pandas:

```bash
python -m pip install pandas
```

Run the script from this folder:

```bash
python analyse_farms.py
```

## Interpretation caution

The sample is small and synthetic. It demonstrates data-handling techniques but cannot support claims about actual crop profitability in Nigeria. Real recommendations require representative data, consistent units, production cycles, input costs and market prices.
