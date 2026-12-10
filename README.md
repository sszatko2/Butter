# Housing Affordability in the United States

An IS 477 data curation project using U.S. county-level data from 2019–2024.

## 1. Contributors

- Aidan Flaherty
- Madelyn McNamara
- Brennan Ryan
- Samantha Szatko

## 2. Summary

Housing affordability has become a major concern in many parts of the United States. Home values have risen in some counties much faster than incomes, while other counties have relatively low housing prices. We wanted to look at these differences using data rather than assuming that every area faces the same situation. Our project asks which counties have the highest home values compared with household income, whether unemployment is related to affordability, how affordability differs across areas, and what county economic output can tell us about local conditions.

We used three sources that describe different parts of county economies. The U.S. Census Bureau's American Community Survey (ACS) gives median home values and household income. The Bureau of Labor Statistics (BLS) provides unemployment rates. The Bureau of Economic Analysis (BEA) provides gross domestic product (GDP) by county. These sources are useful together because housing costs alone do not tell us much about the ability of households to afford them. Each dataset contributes information that the others do not provide. We used county FIPS codes and reporting years to connect the records.

Our main measure of affordability is the median home value divided by the median annual household income. For example, a ratio of three means the median home value is three times the median household income. A higher ratio generally suggests homes are more expensive relative to local incomes. It is only a comparison measure, though. It does not show monthly mortgage payments or account for interest rates, property taxes, insurance, down payments, or other household expenses. We also cannot assume that a county's GDP is the same thing as the income available to its residents.

We focused on collecting, checking, cleaning, joining, and documenting the datasets. We followed the [USGS Science Data Lifecycle Model](https://www.usgs.gov/data-management/data-lifecycle). We obtained six annual ACS extracts, an annual county-data extract from BLS, and a county GDP extract from BEA. We checked the original data for missing or invalid values, cleaned the sources separately, and combined them using matching county codes and years. After integration, we checked for duplicate records, missing fields, and mismatched measurements. The final dataset has **18,518 county-year records** covering 2019–2024. Our [workflow script](run_pipeline.py) performs the whole process in order, and the [saved source data](data/raw/) makes the results reproducible without requiring our personal API key.

For the latest year, 2024, the median county home-value-to-income ratio was **2.923** among counties with usable values. The ratio differed greatly between counties: some were close to one, while others exceeded ten. We also found a correlation of about **0.050** between unemployment and this affordability ratio in 2024, which is a very weak linear relationship. These results suggest that differences in local housing costs and income are more complicated than a single labor market measure can explain. They do not show that unemployment or GDP causes housing prices to rise or fall.

Our final outputs include the [integrated dataset](data/integrated/housing_county_2019_2024.csv), [quality assessment reports](reports/), [summary statistics](results/housing_summary.csv), and a [scatterplot of unemployment and housing affordability](results/housing_vs_unemployment.png). We also include our original data extracts, scripts, data dictionary, metadata, and instructions for repeating the workflow. The project shows both what we can learn from combining public data and the limits of comparing estimates created for different purposes and time periods.

## 3. Data Profile

### 3.1 U.S. Census Bureau - ACS 
**U.S. Census Bureau:** American Community Survey (ACS) 5-Year Estimates, 2019–2024. [Source](https://www.census.gov/programs-surveys/acs)

ACS provides our housing and household income data. The processed dataset is stored in a structured, tabular CSV format containing 19,328 records and seven attributes. Each record represents a county or county-equivalent observation for a given reporting year. Counties are identified using five-digit Federal Information Processing Standards (FIPS) codes. The combination of county FIPS code and reporting year uniquely identifies each record within the dataset. 

The dataset fields are listed below:
| **Attribute** | **Description** |
|---|---|
| `county_fips` | Five-digit county identifier |
| `county_name` | County and state name |
| `year` | Final year of the five-year reporting period |
| `median_household_income` | Median annual household income (USD) |
| `median_home_value` | Median value of owner-occupied housing units (USD) |
| `median_gross_rent` | Median monthly gross rent (USD) |
| `home_value_income_ratio` | Derived housing affordability indicator (unitless ratio) |



The home-value-to-income ratio was derived by our team to serve as the project’s primary measure of housing affordability. This ratio was calculated using the median home value and median household income attributes from the original dataset as follows: 

$$
\text{Home-value-to-income ratio} =
\frac{\text{Median home value}}{\text{Median household income}}
$$

A higher ratio suggests lower affordability. The home-value-to-income ratio does not account for mortgage interest rates, property taxes, insurance, or other costs associated with homeownership, making it a limited estimate of affordability. Median gross rent is not retained in the integrated data because our main measure focuses on home values.

The dataset covers six reporting years from 2019 through 2024. Each reporting year represents a rolling five-year estimate rather than a single calendar year. For example, the 2024 ACS estimates represent data collected between 2020 and 2024. ACS estimates are derived from survey data and are therefore subject to sampling uncertainty. The processed ACS file includes counties and county equivalents across the United States and Puerto Rico. Puerto Rico does not appear in the final integrated data because it is excluded from the BLS and BEA processed files. A small proportion of housing and income measurements are missing from the dataset.  

The processed dataset is available in the repository:
[ACS County Housing and Income Dataset](data/processed/acs_county_housing_income_2019_2024.csv).


#### U.S. Census Bureau API Disclaimer
This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.
The Census ACS data used in this project has been cleaned and transformed for academic research purposes. These are team-processed files, not unmodified Census Bureau publications.

### 3.2 Bureau of Labor Statistics - BLS
**Bureau of Labor Statistics (BLS):** Local Area Unemployment Statistics, 2019–2024. [Source](https://www.bls.gov/lau/)

The Bureau of Labor Statistics (BLS) Local Area Unemployment Statistics (LAUS) dataset provides information on labor market conditions across U.S. counties. The original dataset was obtained as a tab-delimited text file named la.data.64.County.txt, which organizes labor market measurements using series identifiers. The data was subsequently transformed from a long-format structure into a wide-format, tabular CSV dataset containing 18,857 records and six attributes.  Each row represents a unique county-year observation. County FIPS codes were extracted from the original series identifiers to facilitate integration with the ACS and BEA datasets.

The dataset fields are listed below:

| **Attribute** | **Description** |
|---|---|
| `county_fips` | Five-digit county identifier |
| `year` | Reporting year |
| `labor_force` | Number of individuals in the civilian labor force |
| `employment` | Number of employed individuals |
| `unemployment` | Number of unemployed individuals |
| `unemployment_rate` | Unemployment as a percentage of the civilian labor force (%) |

The BLS unemployment rate is our main indicator of local labor market conditions. The unemployment rate represents the percentage of the civilian labor force that is unemployed and is calculated as follows: 


$$
\text{Unemployment rate} =
\frac{\text{Unemployment}}{\text{Labor force}}
\times 100
$$

We examine unemployment alongside affordability without assuming one causes the other.

Although the processed dataset contains four labor market measurements, only the unemployment rate was retained in the integrated dataset. The remaining measurements were used to support data quality verification.

The dataset contains annual average labor market statistics from 2019 through 2024. Annual averages were selected from the original dataset using the reporting period code M13. Labor force, employment, and unemployment measurements are expressed as counts of individuals, while unemployment rates are expressed as percentages. Observations corresponding to Puerto Rico were excluded during data cleaning. The processed dataset has no missing values or duplicate county-year records. 

The processed dataset is available in the repository:
[BLS County Unemployment Dataset](data/processed/bls_county_unemployment_2019_2024.csv).


#### Bureau of Labor Statistics Attribution
The unemployment data used in this project has been cleaned and transformed for academic research purposes. The file is a team-processed version of publicly available BLS statistics.
The Bureau of Labor Statistics is acknowledged as the original source of the Local Area Unemployment Statistics data used in this project.


### 3.3 Bureau of Economic Analysis - BEA
**Bureau of Economic Analysis (BEA):** County Gross Domestic Product, 2019–2024. [Source](https://www.bea.gov/data/gdp/gdp-by-county)

BEA county GDP provides a measure of local economic output. The original dataset was obtained from the BEA’s CAGDP2 table, which contains current-dollar GDP by county and industry. The original CSV file follows a wide-format structure, with separate columns for each reporting year. After selecting total GDP across all industries using LineCode == 1, the dataset was transformed into a long-format structure to establish consistent county-year granularity across the three datasets. The processed CSV file contains 18,762 records and five attributes. Each record is identified by a county FIPS code and reporting year.

The dataset fields are listed below:

| **Attribute** | **Description** |
|---|---|
| `county_fips` | Five-digit county identifier |
| `county_name` | County and state name |
| `year` | Reporting year |
| `gdp_thousands` | Total county GDP in thousands of current dollars (USD) |
| `gdp_current_dollars` | Total county GDP in current dollars (USD) |

GDP measures economic output and gives us another way to compare county economies. The original GDP measurements were expressed in thousands of dollars. Our team converted these measurements into individual dollars by calculating the gdp_current_dollars attribute as follows:

$$
\text{GDP current dollars} =
\text{GDP thousands} \times 1{,}000
$$

Total county GDP has several limitations as an economic indicator as it is influenced by county population and economic size, and changes in nominal GDP may reflect changes in prices rather than changes in real economic output. Furthermore, GDP measures economic production rather than household income or the distribution of wealth within a county.

The dataset contains annual GDP measurements from 2019 through 2024. GDP is measured in current dollars and has not been adjusted for inflation. National and state-level aggregate records from the original dataset were excluded to maintain county-level granularity. Puerto Rico was excluded during data cleaning. The processed dataset contains 78 missing GDP observations, representing approximately 0.42% of all records. No duplicate county-year records are present in the data.

The processed dataset is available in the repository: 
[BEA County GDP Dataset](data/processed/bea_county_gdp_2019_2024.csv).


#### Bureau of Economic Analysis Attribution
The county GDP data used in this project has been cleaned and transformed for academic research purposes. The file is a team-processed version of publicly available BEA statistics.
The Bureau of Economic Analysis is acknowledged as the original source of the county GDP estimates used in this project.


### 3.4 Dataset Integration and Compatibility

All three datasets contain county-level measures for 2019–2024. County FIPS codes provide a standardized geographic identifier across the three sources. The combination of county_fips and year serves as a composite key for integration. Using FIPS codes rather than county names avoids potential inconsistencies in geographic naming conventions. Combining them lets us compare housing affordability, unemployment, and output. 

After standardizing county FIPS codes and reporting years, the three processed datasets were combined using one-to-one inner joins, retaining only county-year observations present in all three datasets. The resulting integrated dataset contains 18,518 records and eight attributes. Each record represents a unique county-year observation. Records with missing numerical measurements were retained for subsequent data quality assessment. No duplicate county-year records are present in the integrated dataset. 

The following table summarizes the attributes retained or derived during integration:

| **Data source** | **Contribution to integrated dataset** |
|---|---|
| ACS | County names, median household income, and median home value |
| BLS | Unemployment rate |
| BEA | Total county GDP in current dollars |
| Derived | Home-value-to-income ratio |
| Shared identifiers | County FIPS code and reporting year |


We recalculated the ratio after joining the sources.

**Geographic compatibility**

The individual datasets do not contain identical county-year observations. As a result, the inner join excluded records that did not have corresponding observations in all three datasets.

| **Dataset** | **Processed records** | **Retained records** | **Excluded records** |
|---|---:|---:|---:|
| ACS | 19,328 | 18,518 | 810 |
| BLS | 18,857 | 18,518 | 339 |
| BEA | 18,762 | 18,518 | 244 |

The join therefore does not cover every county in every year.

**Temporal compatibility**

Although all three datasets use the same reporting years, their underlying measurement periods differ. For example, ACS observations labeled 2024 reflect estimates covering 2020–2024, whereas the corresponding BLS and BEA observations represent annual measurements for 2024. This difference limits year-by-year comparisons.

The integrated dataset is available in the repository: [Integrated County Housing and Economic Dataset](data/integrated/housing_county_2019_2024.csv).

Additional documentation regarding the integration results and county-year matching is available in the [Data Integration Summary](reports/integration_summary.md).


### 3.5 File Storage and Organization

We store our original source extracts in [`data/raw/`](data/raw/), cleaned datasets in [`data/processed/`](data/processed/), and the combined dataset in [`data/integrated/`](data/integrated/). We use CSV and tab-delimited text files because the data is tabular and can be processed with pandas without a database. The scripts are grouped by task in [`scripts/`](scripts/); the original cleaning notebooks are saved in [`notebooks/`](notebooks/). Quality reports are in [`reports/`](reports/), analysis outputs are in [`results/`](results/), and documentation is in [`docs/`](docs/). This keeps original data separate from the files our scripts change.

### 3.6 Ethical and Legal Considerations

The datasets used in this project were obtained from publicly accessible U.S. federal government agencies, including the Census Bureau, Bureau of Labor Statistics, and Bureau of Economic Analysis. Under [17 U.S.C. § 105](https://www.law.cornell.edu/uscode/text/17/105), works produced by the U.S. federal government are generally not subject to U.S. copyright protection. As such, data produced by the federal government are generally available for public reuse, modification, and redistribution, subject to applicable source-specific conditions. To ensure proper attribution and transparency, our team acknowledges each agency as the original source of its respective dataset and identifies the processed and integrated datasets as team-created derivatives rather than official government publications. Our use and modification of these datasets do not imply endorsement or certification of our research by any of the three agencies.

Privacy and confidentiality risks are relatively limited because all three datasets contain aggregated county-level statistics rather than individual-level records. The datasets contain no personally identifiable information, such as individual names, residential addresses, or personal financial records. Although the ACS collects information from individual households, our project uses publicly released aggregate statistics. We combine county-year records, not individual people, so the risk of identifying people is low.

## 4. Data Quality

Data quality was important because the three sources were collected for different purposes and came in different formats. We checked the data before cleaning, checked the processed files before joining them, and checked the combined file afterward. We assessed **accuracy, completeness, timeliness, and consistency** at different stages of the project. Our results are saved in the [raw-data quality report](reports/raw_data_quality.md), [pre-integration assessment](reports/pre_integration_quality.md), [cleaning verification](reports/cleaning_verification.md), and [post-integration assessment](reports/post_integration_quality.md).

### 4.1 Accuracy

For accuracy, we looked for values that could not reasonably be used, such as negative household income, invalid FIPS codes, and unemployment rates outside the expected range. In the raw ACS extracts, we found **79 negative values** used as missing-value codes. These are not real negative housing prices or incomes, so the cleaning script converts them to missing values. Our original BLS extract contained **312 nonnumeric values** among 77,300 annual measurement records. The BEA extract contained **78 missing or nonnumeric GDP measurements** across the reporting years. We identified these problems before the records were cleaned or combined.

We also checked calculated values rather than only looking at their ranges. The cleaning verification found **zero mismatches** when recalculating the available ACS affordability ratios and converting BEA GDP from thousands of dollars into dollars. For BLS, the available labor-force totals agreed with employment plus unemployment, and reported rates matched the underlying counts within the allowed rounding difference. In the integrated dataset, we found no unemployment rates, incomes, home values, or GDP values outside the expected numeric ranges. These checks suggest that the transformations were done consistently, but they cannot independently prove that every estimate published by an agency is correct.

### 4.2 Completeness

Some values were unavailable even after the cleaning steps. In the processed ACS dataset, **107 of 135,296 cells (0.08%)** were blank. These included 49 missing rent values, 24 missing home values, six missing income values, and 28 missing calculated affordability ratios. The processed BLS dataset had **no blank cells**. The processed BEA dataset had **156 of 93,810 cells (0.17%)** blank; 78 missing source GDP values also led to 78 missing converted GDP values.

After joining the datasets, **64 of 148,144 cells (0.04%)** were missing. The final file had 22 missing affordability ratios, 18 missing home values, 18 missing GDP values, and six missing household incomes. We kept these records in the integrated dataset instead of filling them with zero. Using zero would make missing home values or GDP amounts look like real observations. The analysis excludes rows with missing values only when those fields are needed for a particular calculation.

### 4.3 Timeliness

All three processed datasets use reporting years **2019–2024**, so they share a useful time range. However, the years do not mean exactly the same thing. Each ACS observation is a rolling five-year survey estimate ending in the labeled year, while BLS unemployment and BEA GDP are annual measures. For example, the 2024 ACS estimate covers 2020–2024, not just 2024. This makes the sources compatible enough for an exploratory county-year comparison, but it limits conclusions about what happened in a single year. The analysis also ends in 2024, so it should not be presented as a picture of current 2026 housing conditions. Agencies can revise their historical statistics; we therefore saved the input extracts and their [SHA-256 checksums](data/raw/checksums.sha256) so our submitted results can be recreated from the same versions.

### 4.4 Consistency and integration

The source files originally used different layouts and identifier formats. ACS stored state and county codes separately, BLS stored several measures under series identifiers, and BEA stored years in separate columns. We standardized county FIPS codes as five-character identifiers and kept the reporting year as a separate field. The processed sources had **zero duplicate county-year keys**, and the [integration checks](scripts/integration/test_integration.py) also found zero duplicate keys after the join.

We used an inner join, meaning a county-year was retained only if it appeared in all three sources. Of the original records, **810 ACS**, **339 BLS**, and **244 BEA** county-years did not appear in the final matched set. The resulting [integrated file](data/integrated/housing_county_2019_2024.csv) has **18,518 records**. This is evidence that the sources can be linked in a consistent way, but the excluded records mean our results do not cover every possible county-year. We documented the unmatched counts in the [integration summary](reports/integration_summary.md). Overall, the checks support the quality of the cleaned and merged dataset while showing where uncertainty and missing coverage remain.

## 5. Data Cleaning

Prior to data integration, our team performed a series of data cleaning and transformation operations to address data quality issues and establish compatibility across all three datasets. We first worked through the cleaning steps in Jupyter notebooks using Python and pandas. We then put the same steps into separate Python scripts so they can run automatically. The operations performed included identifier and attribute standardization, data type conversion, missing and invalid value handling, and record and attribute filtering. Additional transformations included data restructuring, concatenation, unit conversion, and derived attribute calculation. These operations established consistent county-year granularity and prepared the datasets for integration and analysis.

### 5.1 ACS Data Cleaning

The original ACS dataset stored state and county identifiers in separate attributes, requiring standardization to establish compatibility with the BLS and BEA datasets. These identifiers were imported as strings, zero-padded, and concatenated to establish a standardized five-digit FIPS code while preserving leading zeros. Technical Census variable codes were replaced with descriptive attribute names to improve readability and interpretability. Finally, attributes unrelated to our research objectives were excluded to reduce unnecessary information in the processed dataset.

Housing and income measurements were initially imported as strings and then converted into numeric data types to enable statistical analysis. Unparseable values and negative measurements were converted into missing values to address data validity issues. Missing values were retained rather than replaced with zeros to avoid creating misleading measurements or distorting the calculated home-value-to-income ratio. While this addressed issues of syntactic accuracy, it did not resolve the underlying completeness issues within the dataset.

The original ACS data was stored in separate CSV files for each reporting year. The reporting year was extracted from each filename and stored in a year attribute before the files were concatenated into a single dataset to facilitate longitudinal analysis and establish consistent county-year granularity. The resulting records were then sorted by county FIPS code and reporting year to improve data organization. Finally, the home-value-to-income ratio was calculated to establish the project’s primary measure of housing affordability.

The ACS steps are shown in the [ACS cleaning notebook](notebooks/acs_cleaning.ipynb) and run by [`clean_acs.py`](scripts/cleaning/clean_acs.py).

### 5.2 BLS Data Cleaning
The original BLS dataset contained extraneous whitespace which was stripped from attribute names and string values to prevent inconsistencies during filtering and processing. Observations outside the project’s research period of 2019–2024 were excluded. Since the original dataset contained both monthly and annual labor market observations, records with period code M13 were selected to retain annual averages and establish temporal compatibility with the other datasets.

The original BLS dataset embedded geographic identifiers and labor market measurement codes within its series_id attribute which required extraction and standardization. Five-digit county FIPS codes were extracted to establish a common geographic identifier for integration with the other datasets. Labor market measurement codes were extracted and mapped to descriptive attribute names to improve readability and interpretability. Numerical measurements were converted from strings into numeric data types to enable statistical analysis. Any unparseable values were treated as missing to prevent invalid numerical representations.

The BLS dataset was transformed from a long-format structure into a wide-format structure to establish consistent county-year granularity. The four labor market measurements that were originally stored within a shared value attribute were reorganized into separate attributes to improve usability and ensure that each record represented a unique county-year observation. Records corresponding to Puerto Rico were excluded by filtering out FIPS codes beginning with 72 to align the dataset with the intended geographic scope of the project. Relevant attributes were then selected and reordered to establish a consistent tabular structure.

The BLS steps are shown in the [BLS cleaning notebook](notebooks/bls_cleaning.ipynb) and run by [`clean_bls.py`](scripts/cleaning/clean_bls.py).

### 5.3 BEA Data Cleaning 
The original BEA dataset required geographic identifier standardization and record filtering to establish compatibility with the ACS and BLS datasets. The GeoFIPS attribute was imported as strings to preserve leading zeros, and extraneous whitespace and quotation marks were removed to improve identifier consistency. Records with LineCode == 1 were selected to retain total county GDP across all industries rather than industry-specific measurements. National and state-level aggregate records were excluded by filtering out FIPS codes ending in 000 to maintain county-level granularity. Records corresponding to Puerto Rico were also excluded by filtering out FIPS codes beginning with 72 to align the dataset with the intended geographic scope of the project.

The original BEA dataset followed a wide-format structure, with GDP measurements for each reporting year stored in separate columns. Year columns corresponding to the project’s research period of 2019–2024 were selected, and the dataset was transformed into a long-format structure to establish consistent county-year granularity. Geographic attributes were renamed to establish consistency with the other datasets. GDP measurements were converted from strings into numeric data types to enable statistical analysis, with unparseable values converted into missing values. Missing values were retained rather than replaced with zeros to avoid misrepresenting county-level economic output.

The original GDP measurements were expressed in thousands of current dollars and were converted into individual dollars to standardize the units of measurement, with the resulting values stored in a new gdp_current_dollars attribute. Reporting years were converted from strings into integers to standardize temporal identifiers. Relevant attributes were then selected and reordered to establish a consistent tabular structure. Finally, records were sorted by county FIPS code and reporting year to improve data organization.

The BEA steps are shown in the [BEA cleaning notebook](notebooks/bea_cleaning.ipynb) and run by [`clean_bea.py`](scripts/cleaning/clean_bea.py).

## 6. Findings

### 6.1 Housing affordability across counties

Our [integrated dataset](data/integrated/housing_county_2019_2024.csv) has **18,518 county-year observations** over six reporting years. For the latest year, 2024, it contains 3,091 matched county records. Of those, **3,086** had usable home values and household incomes for our affordability calculation. The [summary statistics](results/housing_summary.csv) show a **median home-value-to-income ratio of 2.923** for these counties. In simple terms, the median home value was just under three times the median household income at the middle of the county distribution.

That median hides some large differences. The 25th percentile was **2.398** and the 75th percentile was **3.649**, meaning that the middle half of counties fell between those values. The 90th percentile was about **4.732**. At the high end, **Teton County, Wyoming**, had a ratio of **13.16**, while **Nantucket County, Massachusetts**, had a ratio of **11.41** and **Kings County, New York**, had a ratio of **11.28**. These examples come from our [top-20 county results](results/top_20_housing_ratios.csv). At the low end of the 2024 data, Stonewall County, Texas, was about **0.85**. These ratios show how different the balance between home values and incomes can be across counties. They do not by themselves tell us whether a particular home is affordable for an individual household.

### 6.2 Changes across reporting years

The median county ratio in the integrated file was about **2.544 in 2019** and **2.923 in 2024**, an increase of roughly **15%** when comparing those two sets of county-year values. This suggests that home values became higher relative to household incomes in the counties covered by our data. We need to be careful with this comparison, though. Each ACS value represents a five-year rolling estimate, the county coverage changes slightly between years, and we are not measuring individual households moving through time. The finding is best treated as a broad pattern in the data, not as a precise measure of the cost of owning a home.

### 6.3 Unemployment and economic output

We also looked at whether counties with higher unemployment had higher affordability ratios. The [analysis notes](results/analysis_notes.md) report a **2024 correlation of 0.050** between county unemployment rates and home-value-to-income ratios. A value this close to zero indicates very little *linear* association in this comparison. Our graph shows counties scattered across many affordability ratios at similar unemployment rates. This does not mean unemployment is unimportant; it means unemployment alone does not explain the differences we observe.

![2024 county unemployment rate compared with home-value-to-income ratio](https://raw.githubusercontent.com/sszatko2/Butter/main/results/housing_vs_unemployment.png)

*Figure 1. Each point is a county with usable 2024 values. The graph is generated by [`analyze_data.py`](scripts/analysis/analyze_data.py).*

BEA GDP adds information about the scale of local economic activity, but total GDP varies greatly with the size of a county. In the 2024 summary, median county GDP was about **$1.38 billion**, while a few very large economies were far higher. We included GDP in the [combined file](data/integrated/housing_county_2019_2024.csv), but our current plot does not establish a relationship between GDP and housing affordability. We would need a better comparison, such as GDP per resident, before drawing that conclusion.

Overall, our results answer the basic county comparison question and show that affordability varies widely. They also demonstrate why careful cleaning and matching are necessary before different public datasets can be used together. The results describe associations, not causes, and should not be used as a complete estimate of housing costs.

## 7. Future Work

The biggest lesson from this project was that finding public datasets was only the beginning. The difficult part was making sure that the information from each source actually meant the same thing when it was combined. The ACS, BLS, and BEA sources all use county identifiers and years, but they have different formats, missing-value conventions, and reporting periods. We learned that it is not enough to place three files next to each other. We needed to standardize the geographic codes, choose the same level of detail, check for missing and duplicate records, and explain what was lost during the join. If we continued the project, we would keep those checks and repeat them whenever we added new data.

One improvement would be to use a more detailed measure of housing affordability. Our current home-value-to-income ratio is easy to calculate and compare, but it does not reflect mortgage interest, property taxes, insurance, down payments, or household debt. It also focuses on the median value of owner-occupied homes rather than the costs faced by renters. We already collected median gross rent from the ACS, although we did not retain it in the integrated dataset. A future version could study rent compared with household income, then compare the rental results with the home-value ratio. That would give us a better picture of households that are not considering homeownership.

We could also examine how affordable housing differs within states instead of only comparing counties nationally. Some states contain both very expensive urban or resort areas and counties with much lower home values. A state-level summary would help us see whether statewide averages hide large local differences. Maps would be useful here because they could show regional patterns more clearly than a table of the top twenty counties. We would still need to check that the counties and geographic boundaries match across years, especially where counties or county equivalents have changed.

Another area for improvement is the GDP analysis. We included current-dollar GDP because it describes local economic output, but it is strongly affected by county size. Comparing total GDP directly with a housing ratio could therefore be misleading. We could add population data to calculate GDP per resident or examine changes in GDP over time. We could also adjust economic measures for inflation before interpreting changes across years. These additions would require checking new sources and documenting how the extra fields were linked, so they should follow the same acquisition, quality, cleaning, and integration steps as the current project.

For unemployment, we would like to go further than a single correlation. Our 2024 result shows a very weak linear relationship, but it does not tell us whether different patterns appear in rural areas, large cities, or different states. A future analysis could compare groups of counties or look at changes over multiple years. We would be careful not to claim that unemployment causes housing prices or that a low unemployment rate automatically means good housing affordability. Both could be affected by other local conditions that are missing from our data.

Finally, we would keep improving the workflow itself. We now have separate scripts that run from saved source extracts through the final analysis. If we update the project later, we could add more automated tests to flag unexpected changes in record counts, verify that each source has the expected columns, and compare new outputs with earlier versions. We could also add clearer logs for failed downloads and a simple summary showing which steps succeeded. Because the original government files sometimes change or block automated access, saving input versions and checksums would remain important. These improvements would make the project easier for another student to understand, reuse, and build on without having to ask our group how everything works.

## 8. Challenges

One of our first challenges was figuring out how to combine data from three different agencies. The datasets contained different kinds of measurements, but they also stored the information in different ways. The Census data had state and county codes in separate fields, BLS used a long list of measurements identified by series codes, and BEA stored the years in separate columns. We had to learn how each source was organized before we could combine anything. Our solution was to turn each source into one row per county and year, use a consistent five-digit county FIPS code, and keep the cleaning steps separate. This made the [integration script](scripts/integration/integrate_data.py) easier to follow and check.

Another challenge was missing or unusable values. Some ACS fields used negative numbers as codes for unavailable estimates, and BEA contained values that could not be converted to numbers. We did not want a missing value to become a real zero in our calculations. Instead, our scripts convert these values to blanks and the [quality reports](reports/) show how many remain. Missing housing values also mean some affordability ratios cannot be calculated. This reduced the number of usable counties for parts of our analysis, but it avoided making the results look more complete than they actually were.

The three datasets also did not include exactly the same county-year records. An inner join gave us 18,518 shared records, but some records from each source had no match. We checked the join keys, looked for duplicate county-year combinations, and documented the excluded counts in the [integration summary](reports/integration_summary.md). We also had to account for Puerto Rico, which is included in the processed ACS data but not in our processed BLS and BEA data. We chose to keep the matched county-year records for consistency rather than fill unmatched records with invented measurements.

Downloading the original data was another practical problem. The Census API sometimes needed an API key, while the BLS site blocked automated requests with a 403 error. We also had to handle unexpected blank entries in the BEA file. We addressed these issues by adding a browser-download fallback for BLS, fixing how the BEA data was read, and saving the smaller source extracts actually used in the project. We also generated SHA-256 checksums. With those saved files, the pipeline can run without relying on our personal email or Census API key. Saving the source data also lets someone repeat the workflow on another computer.

Finally, we had to make the workflow and repository easy for someone outside our group to understand. At first, the scripts were spread across folders named after group members, and the cleaning was mainly shown in notebooks. We reorganized the scripts by task, connected them with one [run-all script](run_pipeline.py), and updated the links in our documentation. We also learned to check our results after moving files, since changing a path can break otherwise working code. The data is not perfect, and the time periods still differ, but these steps made the project much more organized and reproducible.

## 9. Reproducing

This repository is organized so someone else can recreate our processed data, quality reports, integrated dataset, and analysis results from the saved source extracts. The main entry point is [`run_pipeline.py`](run_pipeline.py). It runs the separate scripts in order. **No personal Census API key or BLS contact email is needed when the eight source extracts in [`data/raw/`](data/raw/) are present.**

### 9.1 Software Requirements

Use Python 3.10 or later with the packages pinned in [`requirements.txt`](requirements.txt): pandas, matplotlib, and requests. An internet connection is needed to clone the repository and install packages, but the included raw extracts let the workflow run without downloading the government data again. No database, Jupyter notebook execution, or manual changes to file paths are required.

### 9.2 Get the project and install packages

To reproduce the final project, clone the repository and switch to the `final-project` version:

```bash
git clone https://github.com/sszatko2/Butter.git
cd Butter
git checkout final-project
python3 -m venv ../butter-env
source ../butter-env/bin/activate
python3 -m pip install -r requirements.txt
```

On Windows, create the environment with `py -3 -m venv ../butter-env`, activate it with `..\butter-env\Scripts\activate`, and run the remaining Python commands using `python` rather than `python3`. The environment is created outside the repository so it is not accidentally added to GitHub.

### 9.3 Run the workflow

From the main `Butter` folder, run:

```bash
python3 run_pipeline.py
```

The runner calls the scripts in this order:

1. [Download or verify the saved raw extracts](scripts/acquisition/download_data.py), using [SHA-256 checksums](data/raw/checksums.sha256).
2. [Assess the raw data](scripts/quality/check_raw_data.py) before cleaning.
3. Clean [ACS](scripts/cleaning/clean_acs.py), [BLS](scripts/cleaning/clean_bls.py), and [BEA](scripts/cleaning/clean_bea.py) separately.
4. [Assess the processed source files](scripts/quality/assess_quality.py) and [verify the cleaning](scripts/quality/check_cleaning.py).
5. [Integrate the datasets](scripts/integration/integrate_data.py) and [test the join](scripts/integration/test_integration.py).
6. Run the [post-integration quality assessment](scripts/quality/assess_quality.py), [make the data dictionary](scripts/documentation/make_dictionary.py), and [generate the analysis and graph](scripts/analysis/analyze_data.py).

Each stage uses paths relative to the project folder. The original processing notebooks are kept in [`notebooks/`](notebooks/) for reference, but the automated workflow does not need to open them.

### 9.4 Input data and expected outputs

All **eight saved input extracts** are in [`data/raw/`](data/raw/): six ACS year files in [`data/raw/acs/`](data/raw/acs/), one BLS annual-record extract in [`data/raw/bls/`](data/raw/bls/), and one BEA county GDP extract in [`data/raw/bea/`](data/raw/bea/). Their hashes are recorded in [`data/raw/checksums.sha256`](data/raw/checksums.sha256). The source URLs, reuse information, and extraction steps are in [`docs/data_sources.md`](docs/data_sources.md). The saved source files are smaller than the GitHub size threshold in the assignment.

Successful execution should produce:

| Output | Location | Expected result |
|---|---|---|
| Cleaned ACS, BLS, and BEA CSVs | [`data/processed/`](data/processed/) | 19,328; 18,857; 18,762 rows |
| Combined county-year file | [`data/integrated/housing_county_2019_2024.csv`](data/integrated/housing_county_2019_2024.csv) | **18,518 rows** |
| Raw, pre-join, post-join, and cleaning checks | [`reports/`](reports/) | No duplicate joined county-year keys |
| Data dictionary | [`docs/data_dictionary.md`](docs/data_dictionary.md) | Describes eight integrated columns |
| Summary statistics and top counties | [`results/housing_summary.csv`](results/housing_summary.csv), [`results/top_20_housing_ratios.csv`](results/top_20_housing_ratios.csv) | Latest year 2024 |
| Chart and analysis notes | [`results/housing_vs_unemployment.png`](results/housing_vs_unemployment.png), [`results/analysis_notes.md`](results/analysis_notes.md) | 2024 plot; median ratio **2.923** |

The last line in Terminal should say **`Full workflow completed.`** If a checksum does not match, the script stops instead of silently using a changed file. We also tested a separate copy of the project without an API key or email setting and reproduced the 18,518 combined records.

### 9.5 If source files need to be downloaded again

Normally no extra download step is needed. If an input extract is missing, the [acquisition script](scripts/acquisition/download_data.py) attempts to obtain it from its government source. The Census API may require a free `CENSUS_API_KEY` environment setting, and the BLS site sometimes refuses automated downloads. For that situation, the BLS script explains how to supply its original data file in `data/raw/bls/`. The eight source extracts are already included in this repository, so a normal run does not require downloading them again. Do not put API keys in files or commit them to GitHub.

### 9.6 Licensing and documentation

Our project code is provided under the [MIT License](LICENSE). Government data terms and attribution are documented in [`docs/data_sources.md`](docs/data_sources.md), and the [machine-readable project metadata](metadata.json) and [data dictionary](docs/data_dictionary.md) support reuse. Source and software references are listed below.

## 10. References

### 10.1 Datasets and agency documentation

- U.S. Census Bureau. (n.d.). *American Community Survey (ACS) 5-Year Estimates, 2019–2024.* [ACS data via the Census API](https://www.census.gov/programs-surveys/acs/data/data-via-api.html); [2024 ACS 5-year API documentation](https://www.census.gov/data/developers/data-sets/acs-5year.2024.html). Dataset accessed through the [project acquisition script](scripts/acquisition/download_data.py).
- U.S. Bureau of Labor Statistics. (n.d.). *Local Area Unemployment Statistics (LAUS), County Data.* [LAUS program](https://www.bls.gov/lau/); [original county-series file](https://download.bls.gov/pub/time.series/la/la.data.64.County); [data extraction guidance](https://www.bls.gov/lau/lausad.htm).
- U.S. Bureau of Economic Analysis. (n.d.). *GDP in Current Dollars by County, CAGDP2.* [GDP by county](https://www.bea.gov/data/gdp/gdp-by-county); [CAGDP2 source download](https://apps.bea.gov/regional/zip/CAGDP2.zip).
- U.S. Census Bureau. (n.d.). *Data API Terms of Service.* https://www.census.gov/data/developers/about/terms-of-service.html
- U.S. Bureau of Labor Statistics. (n.d.). *Linking and Copyright Information.* https://www.bls.gov/bls/linksite.htm
- U.S. Bureau of Economic Analysis. (n.d.). *Terms of Use.* https://www.bea.gov/terms-of-use

### 10.2 Software and workflow tools

- Python Software Foundation. (n.d.). *Python 3 Documentation.* https://docs.python.org/3/
- pandas development team. (n.d.). *pandas documentation.* https://pandas.pydata.org/docs/
- Matplotlib Development Team. (n.d.). *Matplotlib documentation.* https://matplotlib.org/stable/
- Requests contributors. (n.d.). *Requests: HTTP for Humans.* https://requests.readthedocs.io/en/latest/
- Project Jupyter. (n.d.). *Jupyter Notebook documentation.* https://docs.jupyter.org/en/latest/
- GitHub, Inc. (n.d.). *GitHub Docs.* https://docs.github.com/

Exact installed versions of the Python packages used by the automated workflow are declared in [`requirements.txt`](requirements.txt). The source files, hashes, and project scripts are included in this repository.

### 10.3 Data lifecycle and legal reference

- U.S. Geological Survey. (n.d.). *Data Lifecycle.* https://www.usgs.gov/data-management/data-lifecycle
- United States Code, Title 17, Section 105. *Subject Matter of Copyright: United States Government Works.* https://www.law.cornell.edu/uscode/text/17/105

## 11. Individual Contribution Summaries

### Aidan Flaherty

I focused on combining our three datasets and making the project easier to run from beginning to end. I worked on matching the county FIPS codes and years so the ACS, BLS, and BEA files could be joined without mixing up locations or reporting periods. I also checked the combined file for duplicate county-year records and looked at how many records did not match between sources. After that, I worked on the workflow that runs the scripts in order and helped reorganize the project folders so someone else could follow the steps more easily. I also worked on the analysis outputs, including the affordability calculations and unemployment graph. One thing I spent a lot of time on was testing the workflow and fixing problems that came up when trying to rerun everything with the original data. The [integration](scripts/integration/integrate_data.py), [workflow](run_pipeline.py), and [analysis](scripts/analysis/analyze_data.py) files show the areas I worked on most.

### Madelyn McNamara
I focused on checking the data cleaning and making sure our results were documented clearly. I went through the processed ACS, BLS, and BEA data to look for missing information, duplicate rows, and differences between the cleaned files and the original source data. I also worked on checking whether the affordability calculations, unemployment totals, and GDP conversions were consistent. Another part of my contribution was documenting the columns in the integrated dataset, including what each field means and which source it came from. I helped organize the status report and keep track of what had been completed and what still needed work. I wanted to make it easier for others to understand what changed during cleaning and why. The [cleaning verification report](reports/cleaning_verification.md) and [data dictionary](docs/data_dictionary.md) document that part of the project.

### Brennan Ryan
I focused on checking the quality of the datasets before and after they were combined. I reviewed the data for missing values, duplicate records, unexpected numbers, and differences in how the sources recorded counties and years. I organized the checks around accuracy, completeness, timeliness, and consistency so we could evaluate more than just missing values. I also looked at whether the information stayed consistent after integration, especially whether joining the datasets created duplicate county-year records or lost records that did not have a match. When the quality reports found missing values, I made sure those issues were documented instead of treating them as if they were not there. I helped explain what the checks could verify and what they could not prove about the original agency data. The [pre-integration](reports/pre_integration_quality.md) and [post-integration](reports/post_integration_quality.md) reports show the work I focused on.

### Samantha Szatko
I focused on finding, downloading, preparing, and describing the three datasets we used. I worked with the Census housing and income data, BLS unemployment data, and BEA county GDP data, and helped organize the source information into files the group could use. I cleaned and arranged the data into CSV format and uploaded the processed datasets to our GitHub repository. I also reviewed the agencies' data-use policies and wrote about privacy, copyright, attribution, and how we could reuse the data in our project. For the final report, I took the lead on the Data Profile section and wrote the descriptions of each dataset, the important columns, and how the sources could be combined. I also worked on the Data Cleaning section to explain the steps used to prepare each dataset. I wanted those sections to explain our work clearly without assuming the reader already knew how the three government datasets were organized.


