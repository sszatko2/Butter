from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "bea" / "cagdp2_total_counties_2019_2024.csv"
OUTPUT = ROOT / "data" / "processed" / "bea_county_gdp_2019_2024.csv"


def main():
    df = pd.read_csv(RAW, dtype={"GeoFIPS": str}, low_memory=False)
    df["GeoFIPS"] = df["GeoFIPS"].astype("string").str.strip().str.strip('"')
    df = df[pd.to_numeric(df["LineCode"], errors="coerce") == 1].copy()
    df = df[df["GeoFIPS"].str.fullmatch(r"\d{5}", na=False)].copy()
    df = df[~df["GeoFIPS"].str.endswith("000") & ~df["GeoFIPS"].str.startswith("72")].copy()
    clean = df.melt(id_vars=["GeoFIPS", "GeoName"], value_vars=[str(y) for y in range(2019, 2025)],
                    var_name="year", value_name="gdp_thousands")
    clean = clean.rename(columns={"GeoFIPS": "county_fips", "GeoName": "county_name"})
    clean["gdp_thousands"] = pd.to_numeric(clean["gdp_thousands"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    clean["gdp_current_dollars"] = clean["gdp_thousands"] * 1000
    clean["year"] = clean["year"].astype(int)
    clean = clean[["county_fips", "county_name", "year", "gdp_thousands", "gdp_current_dollars"]]
    clean = clean.sort_values(["county_fips", "year"])
    if clean.duplicated(["county_fips", "year"]).any():
        raise ValueError("Duplicate BEA county-year records")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(OUTPUT, index=False)
    print(f"Cleaned BEA: {len(clean):,} rows")


if __name__ == "__main__":
    main()
