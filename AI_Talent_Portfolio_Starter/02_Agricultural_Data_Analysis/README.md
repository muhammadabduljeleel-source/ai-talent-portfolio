# Project 2: Agricultural Data Analysis

**Author:** Muhammad Abduljeleel Shinaola  
**Tools:** Python, pandas, CSV  
**Project type:** Independent demonstration

## Question
How do revenue, costs, output, profit and profit margin vary across a small illustrative sample of maize, cassava and rice farms?

## Dataset
`sample_farm_data.csv` contains 10 illustrative farm records. All values are synthetic and created for practice. They must not be presented as real survey findings.

## Method
1. Load the CSV using pandas.
2. Calculate total output = area × yield per hectare.
3. Calculate profit = revenue − cost.
4. Calculate profit margin = profit ÷ revenue × 100.
5. Group observations by crop and calculate descriptive averages.

## Run
Install pandas if needed:
`python -m pip install pandas`

Then run from this folder:
`python analyse_farms.py`

## Interpretation caution
The sample is very small and synthetic. It can demonstrate data-handling skills but cannot support claims about actual crop profitability in Nigeria. Real recommendations require representative data, consistent units, production cycles, input costs and market prices.
