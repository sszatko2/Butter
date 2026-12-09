# Raw Data Quality Assessment

These checks were run before cleaning. The project uses 2019-2024 data.

| Source | Raw extract rows | Missing or invalid values | Key or format check |
|---|---:|---:|---|
| ACS | 19,328 | 0 non-numeric; 79 negative codes | 0 duplicate county-year keys |
| BLS | 77,300 | 312 non-numeric | 0 duplicate series/year/period keys |
| BEA | 3,187 | 78 missing or non-numeric GDP values | 0 invalid five-digit FIPS codes |

**Accuracy:** These checks flag invalid numbers and identifiers. They do not independently prove the agencies' estimates are correct.

**Completeness:** ACS negative missing-value codes and BEA unavailable GDP values become missing values during cleaning. They are not replaced with zero.

**Timeliness:** ACS uses rolling five-year estimates ending in 2019-2024. BLS and BEA use annual measurements. Later agency revisions may change historical values.

**Consistency:** Cleaning creates the same county FIPS and year columns in all three sources, filters BLS annual averages (M13), and retains BEA total GDP only.

**Integration feasibility:** County FIPS and year are shared keys. The project joins cleaned sources on both keys and tests the result for duplicates and mismatched values.

**Source extracts:** The downloaded BLS file is reduced to 2019-2024 annual records. The downloaded BEA table is reduced to total GDP records. These extraction steps are separate from cleaning.
