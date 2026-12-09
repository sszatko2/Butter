from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "acs"
OUTPUT = ROOT / "data" / "processed" / "acs_county_housing_income_2019_2024.csv"


def main():
    files = sorted(RAW.glob("acs5_county_20??.csv"))
    if len(files) != 6:
        raise ValueError("Expected six ACS files for 2019-2024")
    tables = []
    for path in files:
        year = int(path.stem[-4:])
        df = pd.read_csv(path, dtype=str)
        df["county_fips"] = df["state"].str.zfill(2) + df["county"].str.zfill(3)
        df = df.rename(columns={
            "NAME": "county_name",
            "B19013_001E": "median_household_income",
            "B25077_001E": "median_home_value",
            "B25064_001E": "median_gross_rent",
        })
        for column in ["median_household_income", "median_home_value", "median_gross_rent"]:
            df[column] = pd.to_numeric(df[column], errors="coerce")
            df.loc[df[column] < 0, column] = float("nan")
        df["year"] = year
        tables.append(df[["county_fips", "county_name", "year", "median_household_income",
                          "median_home_value", "median_gross_rent"]])
    clean = pd.concat(tables, ignore_index=True).sort_values(["county_fips", "year"])
    clean["home_value_income_ratio"] = clean["median_home_value"] / clean["median_household_income"].replace(0, float("nan"))
    if clean.duplicated(["county_fips", "year"]).any():
        raise ValueError("Duplicate ACS county-year records")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(OUTPUT, index=False)
    print(f"Cleaned ACS: {len(clean):,} rows")


if __name__ == "__main__":
    main()
