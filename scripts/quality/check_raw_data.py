from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
REPORT = ROOT / "reports" / "raw_data_quality.md"


def main():
    acs_files = sorted((RAW / "acs").glob("acs5_county_20??.csv"))
    acs = pd.concat([pd.read_csv(p, dtype=str).assign(year=p.stem[-4:]) for p in acs_files], ignore_index=True)
    bls = pd.read_csv(RAW / "bls" / "la.data.64.County_2019_2024.txt", sep="\t", dtype=str)
    bls.columns = bls.columns.str.strip()
    bls["year"] = bls["year"].str.strip()
    bea = pd.read_csv(RAW / "bea" / "cagdp2_total_counties_2019_2024.csv", dtype=str)

    acs_values = acs[["B19013_001E", "B25077_001E", "B25064_001E"]].apply(pd.to_numeric, errors="coerce")
    bls_values = pd.to_numeric(bls["value"].str.strip(), errors="coerce")
    bea_values = bea[[str(y) for y in range(2019, 2025)]].apply(
        lambda col: pd.to_numeric(col.str.replace(",", "", regex=False), errors="coerce"))
    acs_keys = acs["state"].str.zfill(2) + acs["county"].str.zfill(3) + acs["year"]
    bea_codes = bea["GeoFIPS"].str.strip().str.strip('"')

    lines = [
        "# Raw Data Quality Assessment", "",
        "These checks were run before cleaning. The project uses 2019-2024 data.", "",
        "| Source | Raw extract rows | Missing or invalid values | Key or format check |",
        "|---|---:|---:|---|",
        f"| ACS | {len(acs):,} | {int(acs_values.isna().sum().sum()):,} non-numeric; {int(acs_values.lt(0).sum().sum()):,} negative codes | {int(acs_keys.duplicated().sum()):,} duplicate county-year keys |",
        f"| BLS | {len(bls):,} | {int(bls_values.isna().sum()):,} non-numeric | {int(bls.duplicated(['series_id', 'year', 'period']).sum()):,} duplicate series/year/period keys |",
        f"| BEA | {len(bea):,} | {int(bea_values.isna().sum().sum()):,} missing or non-numeric GDP values | {int((~bea_codes.str.fullmatch(r'\d{5}', na=False)).sum()):,} invalid five-digit FIPS codes |",
        "",
        "**Accuracy:** These checks flag invalid numbers and identifiers. They do not independently prove the agencies' estimates are correct.",
        "",
        "**Completeness:** ACS negative missing-value codes and BEA unavailable GDP values become missing values during cleaning. They are not replaced with zero.",
        "",
        "**Timeliness:** ACS uses rolling five-year estimates ending in 2019-2024. BLS and BEA use annual measurements. Later agency revisions may change historical values.",
        "",
        "**Consistency:** Cleaning creates the same county FIPS and year columns in all three sources, filters BLS annual averages (M13), and retains BEA total GDP only.",
        "",
        "**Integration feasibility:** County FIPS and year are shared keys. The project joins cleaned sources on both keys and tests the result for duplicates and mismatched values.",
        "",
        "**Source extracts:** The downloaded BLS file is reduced to 2019-2024 annual records. The downloaded BEA table is reduced to total GDP records. These extraction steps are separate from cleaning.",
        "",
    ]
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Checked raw data: {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
