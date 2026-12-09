from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "bls" / "la.data.64.County_2019_2024.txt"
OUTPUT = ROOT / "data" / "processed" / "bls_county_unemployment_2019_2024.csv"
NAMES = {"03": "unemployment_rate", "04": "unemployment", "05": "employment", "06": "labor_force"}


def main():
    df = pd.read_csv(RAW, sep="\t", dtype=str)
    df.columns = df.columns.str.strip()
    for column in df.columns:
        df[column] = df[column].str.strip()
    df = df[df["year"].isin([str(y) for y in range(2019, 2025)]) & (df["period"] == "M13")].copy()
    df["county_fips"] = df["series_id"].str[5:10]
    df["measure"] = df["series_id"].str[-2:].map(NAMES)
    df = df[df["measure"].notna()].copy()
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    clean = df.pivot(index=["county_fips", "year"], columns="measure", values="value").reset_index()
    clean.columns.name = None
    clean = clean[["county_fips", "year", "labor_force", "employment", "unemployment", "unemployment_rate"]]
    clean = clean[~clean["county_fips"].str.startswith("72")].copy()
    clean = clean.sort_values(["county_fips", "year"])
    if clean.duplicated(["county_fips", "year"]).any():
        raise ValueError("Duplicate BLS county-year records")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(OUTPUT, index=False)
    print(f"Cleaned BLS: {len(clean):,} rows")


if __name__ == "__main__":
    main()
