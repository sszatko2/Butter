# Cleaning Verification

This review checks the processed data created by the cleaning scripts and compares them with the acquired source extracts.

## ACS

Processed file: `data/processed/acs_county_housing_income_2019_2024.csv`
Processed rows: 19,328; columns: 7.
Exact duplicate rows: 0.
Missing values in processed file: 107.
Affordability ratio mismatches (among available values): 0.
Source extract files: `data/raw/acs/acs5_county_2019.csv`, `data/raw/acs/acs5_county_2020.csv`, `data/raw/acs/acs5_county_2021.csv`, `data/raw/acs/acs5_county_2022.csv`, `data/raw/acs/acs5_county_2023.csv`, `data/raw/acs/acs5_county_2024.csv`.
Source extract rows: 19,328; processed rows: 19,328.
Cleaning notebook: `notebooks/acs_cleaning.ipynb`

## BLS

Processed file: `data/processed/bls_county_unemployment_2019_2024.csv`
Processed rows: 18,857; columns: 6.
Exact duplicate rows: 0.
Missing values in processed file: 0.
Labor force total mismatches: 0.
Unemployment rate mismatches beyond rounding: 0.
Source extract files: `data/raw/bls/la.data.64.County_2019_2024.txt`.
Source extract rows: 77,300; processed rows: 18,857.
The BLS records are pivoted from four measurements per county-year into one row.
Cleaning notebook: `notebooks/bls_cleaning.ipynb`

## BEA

Processed file: `data/processed/bea_county_gdp_2019_2024.csv`
Processed rows: 18,762; columns: 5.
Exact duplicate rows: 0.
Missing values in processed file: 156.
GDP conversion mismatches (thousands to dollars): 0.
Source extract files: `data/raw/bea/cagdp2_total_counties_2019_2024.csv`.
Source extract rows: 3,187; processed rows: 18,762.
Each BEA county row is expanded into six reporting years.
Cleaning notebook: `notebooks/bea_cleaning.ipynb`

## Follow-up

The original source links and extraction steps are in `docs/data_sources.md`. The cleaning scripts under `scripts/cleaning/` regenerate each processed CSV. The checks above verify derived values but do not by themselves prove the agencies’ original estimates are accurate.
