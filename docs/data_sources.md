# Data Sources and Reuse

The project uses public county-level estimates from three U.S. federal agencies.

| Source | Original download | Data used |
|---|---|---|
| U.S. Census Bureau, ACS 5-year API | `https://api.census.gov/data/{year}/acs/acs5` | 2019–2024 county housing and income estimates |
| U.S. Bureau of Labor Statistics, LAUS | https://download.bls.gov/pub/time.series/la/la.data.64.County | Annual county labor statistics, 2019–2024 (M13) |
| U.S. Bureau of Economic Analysis, CAGDP2 | https://apps.bea.gov/regional/zip/CAGDP2.zip | County GDP in current dollars, 2019–2024 (LineCode 1) |

The script `scripts/acquisition/download_data.py` saves the six ACS CSVs, a year-and-period extract of the BLS file, and a total-GDP extract of the BEA file in `data/raw/`. These are source extracts, not the cleaned or joined datasets. The script writes their SHA-256 hashes to `data/raw/checksums.sha256` and verifies those hashes each time it runs. The original BLS download is much larger than the saved extract.

The source files come from U.S. federal agencies and are generally public-domain U.S. government works under 17 U.S.C. § 105, subject to each agency's notices and any third-party material. We identify the original sources and do not imply their endorsement. Census API products should not be presented as official Census Bureau products. Review the agency terms at https://www.census.gov/about/policies/copyright.html, https://www.bls.gov/bls/linksite.htm, and https://www.bea.gov/terms-of-use.

The team's original code is licensed under the MIT License in `LICENSE` once all contributors agree to that license. That software license does not replace the source agencies' terms. The numbers can change when agencies revise their data. The saved input extracts and checksums preserve the exact data version used for the submitted results.
