from pathlib import Path
import csv
import hashlib
import io
import os
import zipfile

import requests

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
CHECKSUMS = RAW / "checksums.sha256"
YEARS = range(2019, 2025)


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def expected_hashes():
    if not CHECKSUMS.exists():
        return {}
    result = {}
    for line in CHECKSUMS.read_text().splitlines():
        if line.strip():
            digest, name = line.split("  ", 1)
            result[name] = digest
    return result


def download_acs(year, path):
    url = f"https://api.census.gov/data/{year}/acs/acs5"
    params = {
        "get": "NAME,B19013_001E,B25077_001E,B25064_001E",
        "for": "county:*",
        "in": "state:*",
    }
    if os.environ.get("CENSUS_API_KEY"):
        params["key"] = os.environ["CENSUS_API_KEY"]
    response = requests.get(url, params=params, timeout=90)
    response.raise_for_status()
    rows = response.json()
    if len(rows) < 100:
        raise ValueError(f"Census returned too few rows for {year}")
    with path.open("w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(rows)


def save_bls_rows(lines, path):
    count = 0
    years = {str(year) for year in YEARS}
    with path.open("w", encoding="utf-8", newline="") as output:
        for i, line in enumerate(lines):
            if not line:
                continue
            text = line.decode("utf-8-sig").rstrip("\r\n") if isinstance(line, bytes) else line.rstrip("\r\n")
            if i == 0:
                fields = [name.strip() for name in text.split("\t")]
                year_col = fields.index("year")
                period_col = fields.index("period")
                output.write(text + "\n")
                continue
            values = text.split("\t")
            if len(values) <= max(year_col, period_col):
                continue
            if values[year_col].strip() in years and values[period_col].strip() == "M13":
                output.write(text + "\n")
                count += 1
    if count < 100:
        raise ValueError("BLS source file did not contain enough annual county records")
    print(f"Saved {count:,} BLS records for 2019-2024")


def download_bls(path):
    folder = RAW / "bls"
    local_files = [folder / "la.data.64.County", folder / "la.data.64.County.txt"]
    original = next((item for item in local_files if item.exists()), None)
    if original:
        print(f"Using BLS file downloaded in browser: {original.name}")
        with original.open("rb") as source:
            save_bls_rows(source, path)
        return

    url = "https://download.bls.gov/pub/time.series/la/la.data.64.County"
    headers = {"User-Agent": os.environ.get("BLS_USER_AGENT", "Butter data project")}
    with requests.get(url, headers=headers, stream=True, timeout=120) as response:
        if response.status_code == 403:
            raise RuntimeError(
                "BLS blocked the automatic download (403). Open this link in your browser:\n"
                f"{url}\n"
                "Save the file in data/raw/bls/, then run python3 run_pipeline.py again.\n"
                "The script will extract the needed years automatically."
            )
        response.raise_for_status()
        save_bls_rows(response.iter_lines(chunk_size=65536), path)


def download_bea(path):
    url = "https://apps.bea.gov/regional/zip/CAGDP2.zip"
    temporary = path.with_suffix(".zip.part")
    try:
        with requests.get(url, stream=True, timeout=120) as response:
            response.raise_for_status()
            with temporary.open("wb") as file:
                for chunk in response.iter_content(1024 * 1024):
                    if chunk:
                        file.write(chunk)
        with zipfile.ZipFile(temporary) as archive:
            matches = [name for name in archive.namelist()
                       if "CAGDP2" in name.upper() and "ALL_AREAS" in name.upper() and name.lower().endswith(".csv")]
            if len(matches) != 1:
                raise ValueError(f"Expected one BEA all-areas CSV; found {matches}")
            with archive.open(matches[0]) as source, path.open("w", newline="", encoding="utf-8") as target:
                reader = csv.DictReader(io.TextIOWrapper(source, encoding="cp1252", newline=""))
                columns = ["GeoFIPS", "GeoName", "LineCode", *[str(y) for y in YEARS]]
                if not set(columns).issubset(reader.fieldnames or []):
                    raise ValueError("BEA file does not have the expected columns")
                writer = csv.DictWriter(target, fieldnames=columns)
                writer.writeheader()
                count = 0
                for row in reader:
                    code = (row.get("GeoFIPS") or "").strip().strip('"')
                    line_code = (row.get("LineCode") or "").strip()
                    if line_code == "1" and len(code) == 5 and code.isdigit():
                        writer.writerow({name: row[name] for name in columns})
                        count += 1
        if count < 100:
            raise ValueError("BEA download contained too few county GDP records")
    finally:
        temporary.unlink(missing_ok=True)


def main():
    jobs = [(RAW / "acs" / f"acs5_county_{year}.csv", lambda p, year=year: download_acs(year, p))
            for year in YEARS]
    jobs += [
        (RAW / "bls" / "la.data.64.County_2019_2024.txt", download_bls),
        (RAW / "bea" / "cagdp2_total_counties_2019_2024.csv", download_bea),
    ]
    recorded = expected_hashes()
    for path, download in jobs:
        path.parent.mkdir(parents=True, exist_ok=True)
        relative = path.relative_to(ROOT).as_posix()
        if not path.exists():
            print(f"Downloading {relative}", flush=True)
            temporary = path.with_name(path.name + ".part")
            try:
                download(temporary)
                if temporary.stat().st_size == 0:
                    raise ValueError(f"Empty download: {relative}")
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)
        actual = sha256(path)
        if relative in recorded and actual != recorded[relative]:
            raise ValueError(f"Checksum mismatch for {relative}. Check whether the source changed.")
        recorded[relative] = actual
        print(f"Verified {relative}")
    CHECKSUMS.parent.mkdir(parents=True, exist_ok=True)
    CHECKSUMS.write_text("".join(f"{recorded[name]}  {name}\n" for name in sorted(recorded)), encoding="utf-8")
    print("Raw inputs ready and SHA-256 checks recorded")


if __name__ == "__main__":
    main()
