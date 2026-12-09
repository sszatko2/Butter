from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
steps = [
    ("scripts/acquisition/download_data.py", []),
    ("scripts/quality/check_raw_data.py", []),
    ("scripts/cleaning/clean_acs.py", []),
    ("scripts/cleaning/clean_bls.py", []),
    ("scripts/cleaning/clean_bea.py", []),
    ("scripts/quality/assess_quality.py", ["before"]),
    ("scripts/quality/check_cleaning.py", []),
    ("scripts/integration/integrate_data.py", []),
    ("scripts/integration/test_integration.py", []),
    ("scripts/quality/assess_quality.py", ["after"]),
    ("scripts/documentation/make_dictionary.py", []),
    ("scripts/analysis/analyze_data.py", []),
]

for script, args in steps:
    print(f"Running {Path(script).name}", flush=True)
    subprocess.run([sys.executable, str(root / script), *args], cwd=root, check=True)

print("Full workflow completed.")
