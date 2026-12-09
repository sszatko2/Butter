from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[2]
raw_dir = root / "data" / "raw"
processed = root / "data" / "processed"
reports = root / "reports"
sources = {
    "acs": "acs_county_housing_income_2019_2024.csv",
    "bls": "bls_county_unemployment_2019_2024.csv",
    "bea": "bea_county_gdp_2019_2024.csv"
}


def find_raw(name):
    if name == "acs":
        return sorted((raw_dir / "acs").glob("acs5_county_20??.csv"))
    if name == "bls":
        return [raw_dir / "bls" / "la.data.64.County_2019_2024.txt"]
    return [raw_dir / "bea" / "cagdp2_total_counties_2019_2024.csv"]


def main():
    reports.mkdir(exist_ok=True)
    lines = ["# Cleaning Verification", "", "This review checks the processed data created by the cleaning scripts and compares them with the acquired source extracts.", ""]
    for name, filename in sources.items():
        lines += [f"## {name.upper()}", ""]
        path = processed / filename
        if not path.exists():
            lines += [f"Processed file missing: `{path.relative_to(root)}`", ""]
            continue
        clean = pd.read_csv(path, dtype=str, low_memory=False)
        lines += [f"Processed file: `{path.relative_to(root)}`", f"Processed rows: {len(clean):,}; columns: {len(clean.columns)}.", f"Exact duplicate rows: {int(clean.duplicated().sum()):,}."]
        blanks = int(clean.isna().sum().sum())
        lines.append(f"Missing values in processed file: {blanks:,}.")
        if name == "acs":
            value = pd.to_numeric(clean["median_home_value"], errors="coerce")
            income = pd.to_numeric(clean["median_household_income"], errors="coerce")
            recorded = pd.to_numeric(clean["home_value_income_ratio"], errors="coerce")
            expected = value / income.replace(0, float("nan"))
            mismatch = (expected - recorded).abs().gt(0.000001)
            lines.append(f"Affordability ratio mismatches (among available values): {int(mismatch.sum()):,}.")
        elif name == "bls":
            labor = pd.to_numeric(clean["labor_force"], errors="coerce")
            employment = pd.to_numeric(clean["employment"], errors="coerce")
            unemployment = pd.to_numeric(clean["unemployment"], errors="coerce")
            rate = pd.to_numeric(clean["unemployment_rate"], errors="coerce")
            total_mismatch = (labor - employment - unemployment).abs().gt(0.1)
            rate_mismatch = (unemployment / labor * 100 - rate).abs().gt(0.11)
            lines.append(f"Labor force total mismatches: {int(total_mismatch.sum()):,}.")
            lines.append(f"Unemployment rate mismatches beyond rounding: {int(rate_mismatch.sum()):,}.")
        elif name == "bea":
            thousands = pd.to_numeric(clean["gdp_thousands"], errors="coerce")
            dollars = pd.to_numeric(clean["gdp_current_dollars"], errors="coerce")
            mismatch = (thousands * 1000 - dollars).abs().gt(0.01)
            lines.append(f"GDP conversion mismatches (thousands to dollars): {int(mismatch.sum()):,}.")
        raw_paths = [p for p in find_raw(name) if p.exists()]
        if raw_paths:
            total_rows = 0
            for raw_path in raw_paths:
                separator = "\t" if raw_path.suffix == ".txt" else ","
                raw = pd.read_csv(raw_path, sep=separator, dtype=str, low_memory=False)
                total_rows += len(raw)
            lines.append(f"Source extract files: {', '.join(f'`{p.relative_to(root)}`' for p in raw_paths)}.")
            lines.append(f"Source extract rows: {total_rows:,}; processed rows: {len(clean):,}.")
            if name == "bls":
                lines.append("The BLS records are pivoted from four measurements per county-year into one row.")
            if name == "bea":
                lines.append("Each BEA county row is expanded into six reporting years.")
        else:
            lines.append("Source extract not found in `data/raw/`.")
        notebooks = sorted((root / "notebooks").glob(f"*{name}*.ipynb")) if (root / "notebooks").exists() else []
        lines.append("Cleaning notebook: " + ", ".join(f"`{p.relative_to(root)}`" for p in notebooks) if notebooks else "Cleaning notebook not found automatically. Check the repository file names.")
        lines += [""]
    lines += ["## Follow-up", "", "The original source links and extraction steps are in `docs/data_sources.md`. The cleaning scripts under `scripts/cleaning/` regenerate each processed CSV. The checks above verify derived values but do not by themselves prove the agencies’ original estimates are accurate.", ""]
    output = reports / "cleaning_verification.md"
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
