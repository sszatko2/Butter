# *Project Title*
## 1. Contributors
- Aidan Flaherty
- Madelyn McNamara
- Brennan Ryan
- Samantha Szatko

## 2. Summary *500-600 words*
- Description of project
- Motivation
- Research Questions(s)
- Data Lifecycle Model
- Summary of Findings

## 3. Data Profile

### 3.1 U.S. Census Bureau - ACS 
**U.S. Census Bureau:** American Community Survey (ACS) 5-Year Estimates, 2019–2024. [Source](https://www.census.gov/programs-surveys/acs)

The American Community Survey (ACS) dataset serves as the primary source of housing and household income information for our project. The processed dataset is stored in a structured, tabular CSV format containing 19,328 records and seven attributes. Each record represents a county or county-equivalent observation for a given reporting year. Counties are identified using five-digit Federal Information Processing Standards (FIPS) codes. The combination of county FIPS code and reporting year uniquely identifies each record within the dataset. 

The dataset attributes are outlined below:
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

A higher ratio indicates that home values are greater relative to household income, suggesting lower housing affordability. The home value to income ratio does not account for mortgage interest rates, property taxes, insurance, or other costs associated with homeownership, making it a limited estimate of affordability. Although median gross rent provides additional information about rental housing costs, it was not retained in the integrated dataset, as our primary measure of housing affordability focuses on home values relative to household income.

The dataset covers six reporting years from 2019 through 2024. Each reporting year represents a rolling five-year estimate rather than a single calendar year. For example, the 2024 ACS estimates represent data collected between 2020 and 2024. ACS estimates are derived from survey data and are therefore subject to sampling uncertainty. The processed dataset includes counties and county equivalents across the United States and Puerto Rico. A small proportion of housing and income measurements are missing from the dataset.  

The processed dataset is available in the repository:
[ACS County Housing and Income Dataset](https://github.com/sszatko2/Butter/blob/main/data/processed/acs_county_housing_income_2019_2024.csv).


#### U.S. Census Bureau API Disclaimer
This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.
The Census ACS data used in this project has been cleaned and transformed for academic research purposes. The resulting datasets are team-processed derivatives and should not be represented as unmodified Census Bureau publications.

### 3.2 Bureau of Labor Statistics - BLS
**Bureau of Labor Statistics (BLS):** Local Area Unemployment Statistics, 2019–2024. [Source](https://www.bls.gov/lau/)

The Bureau of Labor Statistics (BLS) Local Area Unemployment Statistics (LAUS) dataset provides information on labor market conditions across U.S. counties. The original dataset was obtained as a tab-delimited text file named la.data.64.County.txt, which organizes labor market measurements using series identifiers. The data was subsequently transformed from a long-format structure into a wide-format, tabular CSV dataset containing 18,857 records and six attributes.  Each row represents a unique county-year observation. County FIPS codes were extracted from the original series identifiers to facilitate integration with the ACS and BEA datasets.

The dataset attributes are outlined below:

| **Attribute** | **Description** |
|---|---|
| `county_fips` | Five-digit county identifier |
| `year` | Reporting year |
| `labor_force` | Number of individuals in the civilian labor force |
| `employment` | Number of employed individuals |
| `unemployment` | Number of unemployed individuals |
| `unemployment_rate` | Unemployment as a percentage of the civilian labor force (%) |

The unemployment rate attribute was obtained directly from the BLS dataset and serves as our project's primary indicator of local labor market conditions. It allows us to examine the relationship between unemployment and housing affordability. The unemployment rate represents the percentage of the civilian labor force that is unemployed and is calculated as follows: 


$$
\text{Unemployment rate} =
\frac{\text{Unemployment}}{\text{Labor force}}
\times 100
$$

Higher unemployment may be associated with reduced household purchasing power and changes in housing demand. However, our analysis investigates these relationships rather than assuming that unemployment directly causes changes in housing affordability.

Although the processed dataset contains four labor market measurements, only the unemployment rate was retained in the integrated dataset. The remaining measurements were used to support data quality verification.

The dataset contains annual average labor market statistics from 2019 through 2024. Annual averages were selected from the original dataset using the reporting period code M13. Labor force, employment, and unemployment measurements are expressed as counts of individuals, while unemployment rates are expressed as percentages. Observations corresponding to Puerto Rico were excluded during data cleaning. The processed dataset contains no missing values or duplicate county-year records. 

The processed dataset is available in the repository:
[BLS County Unemployment Dataset](https://github.com/sszatko2/Butter/blob/main/data/processed/bls_county_unemployment_2019_2024.csv).


#### Bureau of Labor Statistics Attribution
The unemployment data used in this project has been cleaned and transformed for academic research purposes. The resulting dataset is a team-processed derivative of publicly available BLS statistics.
The Bureau of Labor Statistics is acknowledged as the original source of the Local Area Unemployment Statistics data used in this project.


### 3.3 Bureau of Economic Analysis - BEA
**Bureau of Economic Analysis (BEA):** County Gross Domestic Product, 2019–2024. [Source](https://www.bea.gov/data/gdp/gdp-by-county)

The Bureau of Economic Analysis (BEA) County Gross Domestic Product dataset provides a measure of economic output across U.S. counties. The original dataset was obtained from the BEA’s CAGDP2 table, which contains current-dollar GDP by county and industry. The original CSV file follows a wide-format structure, with separate columns for each reporting year. After selecting total GDP across all industries using LineCode == 1, the dataset was transformed into a long-format structure to establish consistent county-year granularity across the three datasets. The processed CSV file contains 18,762 records and five attributes. Each record is identified by a county FIPS code and reporting year.

The dataset attributes are outlined below:

| **Attribute** | **Description** |
|---|---|
| `county_fips` | Five-digit county identifier |
| `county_name` | County and state name |
| `year` | Reporting year |
| `gdp_thousands` | Total county GDP in thousands of current dollars (USD) |
| `gdp_current_dollars` | Total county GDP in current dollars (USD) |

GDP measures the value of final goods and services produced within a geographic area and allows our team to investigate whether differences in county-level economic output are associated with differences in housing affordability. The original GDP measurements were expressed in thousands of dollars. Our team converted these measurements into individual dollars by calculating the gdp_current_dollars attribute as follows:

$$
\text{GDP current dollars} =
\text{GDP thousands} \times 1{,}000
$$

Total county GDP has several limitations as an economic indicator as it is influenced by county population and economic size, and changes in nominal GDP may reflect changes in prices rather than changes in real economic output. Furthermore, GDP measures economic production rather than household income or the distribution of wealth within a county.

The dataset contains annual GDP measurements from 2019 through 2024. GDP is measured in current dollars and has not been adjusted for inflation. National and state-level aggregate records from the original dataset were excluded to maintain county-level granularity. Puerto Rico was excluded during data cleaning. The processed dataset contains 78 missing GDP observations, representing approximately 0.42% of all records. No duplicate county-year records are present in the data.

The processed dataset is available in the repository: 
[BEA County GDP Dataset](https://github.com/sszatko2/Butter/blob/main/data/processed/bea_county_gdp_2019_2024.csv).


#### Bureau of Economic Analysis Attribution
The county GDP data used in this project has been cleaned and transformed for academic research purposes. The resulting dataset is a team-processed derivative of publicly available BEA statistics.
The Bureau of Economic Analysis is acknowledged as the original source of the county GDP estimates used in this project.


### 3.4 Dataset Integration and Compatibility

The ACS, BLS, and BEA datasets were selected for their complementary socioeconomic measurements and shared geographic and temporal characteristics. All three processed datasets cover the reporting years 2019 through 2024 and share county-level geographic granularity. County FIPS codes provide a standardized geographic identifier across the three sources. The combination of county_fips and year serves as a composite key for integration. Using FIPS codes rather than county names avoids potential inconsistencies in geographic naming conventions. Combining the datasets allows our team to examine housing affordability alongside labor market conditions and economic output. 

After standardizing county FIPS codes and reporting years, the three processed datasets were combined using one-to-one inner joins, retaining only county-year observations present in all three datasets. The three processed datasets were combined using an inner join on county FIPS codes and reporting years, retaining only county-year observations present in all three datasets. The resulting integrated dataset contains 18,518 records and eight attributes. Each record represents a unique county-year observation. Records with missing numerical measurements were retained for subsequent data quality assessment. No duplicate county-year records are present in the integrated dataset. 

The following table summarizes the attributes retained or derived during integration:

| **Data source** | **Contribution to integrated dataset** |
|---|---|
| ACS | County names, median household income, and median home value |
| BLS | Unemployment rate |
| BEA | Total county GDP in current dollars |
| Derived | Home-value-to-income ratio |
| Shared identifiers | County FIPS code and reporting year |


The home-value-to-income ratio was recalculated during integration using the retained ACS measurements.

**Geographic compatibility**

The individual datasets do not contain identical county-year observations. As a result, the inner join excluded records that did not have corresponding observations in all three datasets.

| **Dataset** | **Processed records** | **Retained records** | **Excluded records** |
|---|---:|---:|---:|
| ACS | 19,328 | 18,518 | 810 |
| BLS | 18,857 | 18,518 | 339 |
| BEA | 18,762 | 18,518 | 244 |

Consequently, the integrated dataset does not necessarily represent every U.S. county in every reporting year, which may limit the geographic representativeness of our analysis.

**Temporal compatibility**

Although all three datasets use the same reporting years, their underlying measurement periods differ. For example, ACS observations labeled 2024 reflect estimates covering 2020–2024, whereas the corresponding BLS and BEA observations represent annual measurements for 2024. This distinction should be considered when interpreting relationships between housing affordability and annual economic conditions.

The integrated dataset is available in the repository: [Integrated County Housing and Economic Dataset](https://github.com/sszatko2/Butter/blob/main/data/integrated/housing_county_2019_2024.csv).

Additional documentation regarding the integration results and county-year matching is available in the [Data Integration Summary](https://github.com/sszatko2/Butter/blob/main/reports/integration_summary.md).


### 3.5 Ethical and Legal Considerations

The datasets used in this project were obtained from publicly accessible U.S. federal government agencies, including the Census Bureau, Bureau of Labor Statistics, and Bureau of Economic Analysis. Under [17 U.S.C. § 105](https://www.law.cornell.edu/uscode/text/17/105), works produced by the U.S. federal government are generally not subject to U.S. copyright protection. As such, data produced by the federal government are generally available for public reuse, modification, and redistribution, subject to applicable source-specific conditions. To ensure proper attribution and transparency, our team acknowledges each agency as the original source of its respective dataset and identifies the processed and integrated datasets as team-created derivatives rather than official government publications. Our use and modification of these datasets do not imply endorsement or certification of our research by any of the three agencies.

Privacy and confidentiality risks are relatively limited because all three datasets contain aggregated county-level statistics rather than individual-level records. The datasets contain no personally identifiable information, such as individual names, residential addresses, or personal financial records. Although the ACS collects information from individual households, our project uses publicly released aggregate statistics. Our team integrated records at the county-year level rather than linking individual people or households across datasets. Consequently, the integration process presents relatively low risks of individual identification or disclosure of confidential information.

## 4. Data Quality *500-1000 words*

- **Summarize quality assessement**
- **Accuracy assessment:**
- **Completeness assessment:**
- **Timeliness assessment:**
- **Consistency assessment:**

## 5. Data Cleaning *max 1000 words*

Prior to data integration, our team performed a series of data cleaning and transformation operations to address data quality issues and establish compatibility across all three datasets. Data cleaning was performed through Jupyter Notebooks using Python and the pandas library. The operations performed included identifier and attribute standardization, data type conversion, missing and invalid value handling, and record and attribute filtering. Additional transformations included data restructuring, concatenation, unit conversion, and derived attribute calculation. These operations established consistent county-year granularity and prepared the datasets for integration and analysis.

### 5.1 ACS Data Cleaning

The original ACS dataset stored state and county identifiers in separate attributes, requiring standardization to establish compatibility with the BLS and BEA datasets. These identifiers were imported as strings, zero-padded, and concatenated to establish a standardized five-digit FIPS code while preserving leading zeros. Technical Census variable codes were replaced with descriptive attribute names to improve readability and interpretability. Finally, attributes unrelated to our research objectives were excluded to reduce unnecessary information in the processed dataset.

Housing and income measurements were initially imported as strings and then converted into numeric data types to enable statistical analysis. Unparseable values and negative measurements were converted into missing values to address data validity issues. Missing values were retained rather than replaced with zeros to avoid creating misleading measurements or distorting the calculated home-value-to-income ratio. While this addressed issues of syntactic accuracy, it did not resolve the underlying completeness issues within the dataset.

The original ACS data was stored in separate CSV files for each reporting year. The reporting year  was extracted from each filename and stored in a year attribute before the files were concatenated into a single dataset to facilitate longitudinal analysis and establish consistent county-year granularity. The resulting records were then sorted by county FIPS code and reporting year to improve data organization. Finally, the home-value-to-income ratio was calculated to establish the project’s primary measure of housing affordability.

The ACS cleaning and transformation operations are documented in the [ACS Cleaning Notebook](https://github.com/sszatko2/Butter/blob/main/data_cleaning_files/acs_cleaning.ipynb).

### 5.2 BLS Data Cleaning
The original BLS dataset contained extraneous whitespace which was stripped from attribute names and string values to prevent inconsistencies during filtering and processing. Observations outside the project’s research period of 2019-2024 were excluded. Since the original dataset contained both monthly and annual labor market observations, records with period code M13 were selected to retain annual averages and establish temporal compatibility with the other datasets.

The original BLS dataset embedded geographic identifiers and labor market measurement codes within its series_id attribute which required extraction and standardization. Five-digit county FIPS codes were extracted to establish a common geographic identifier for integration with the other datasets. Labor market measurement codes were extracted and mapped to descriptive attribute names to improve readability and interpretability. Numerical measurements were converted from strings into numeric data types to enable statistical analysis. Any unparseable values were treated as missing to prevent invalid numerical representations.

The BLS dataset was transformed from a long-format structure into a wide-format structure to establish consistent county-year granularity. The four labor market measurements that were originally stored within a shared value attribute were reorganized into separate attributes to improve usability and ensure that each record represented a unique county-year observation. Records corresponding to Puerto Rico were excluded by filtering out FIPS codes beginning with 72 to align the dataset with the intended geographic scope of the project. Relevant attributes were then selected and reordered to establish a consistent tabular structure.

The BLS cleaning and transformation operations are documented in the [BLS Cleaning Notebook](https://github.com/sszatko2/Butter/blob/main/data_cleaning_files/bls_cleaning.ipynb).

### 5.3 BEA Data Cleaning 
The original BEA dataset required geographic identifier standardization and record filtering to establish compatibility with the ACS and BLS datasets. The GeoFIPS attribute was imported as strings to preserve leading zeros, and extraneous whitespace and quotation marks were removed to improve identifier consistency. Records with LineCode == 1 were selected to retain total county GDP across all industries rather than industry-specific measurements. National and state-level aggregate records were excluded by filtering out FIPS codes ending in 000 to maintain county-level granularity. Records corresponding to Puerto Rico were also excluded by filtering out FIPS codes beginning with 72 to align the dataset with the intended geographic scope of the project.

The original BEA dataset followed a wide-format structure, with GDP measurements for each reporting year stored in separate columns. Year columns corresponding to the project’s research period of 2019-2024 were selected, and the dataset was transformed into a long-format structure to establish consistent county-year granularity. Geographic attributes were renamed to establish consistency with the other datasets. GDP measurements were converted from strings into numeric data types to enable statistical analysis, with unparseable values converted into missing values. Missing values were retained rather than replaced with zeros to avoid misrepresenting county-level economic output.

The original GDP measurements were expressed in thousands of current dollars and were converted into individual dollars to standardize the units of measurement, with the resulting values stored in a new gdp_current_dollars attribute. Reporting years were converted from strings into integers to standardize temporal identifiers. Relevant attributes were then selected and reordered to establish a consistent tabular structure. Finally, records were sorted by county FIPS code and reporting year to improve data organization.

The BEA cleaning and transformation operations are documented in the [BEA Cleaning Notebook](https://github.com/sszatko2/Butter/blob/main/data_cleaning_files/bea_cleaning.ipynb).

## 6. Findings *500 words*
### 6.1 Analysis Results
- **Describe any findings including numeric results**
- **Include at least one visualization**

## 6.2 Interpretation of Findings

## 7. Future Work *500-1000 words*

- **Brief description of any lessons learned and potential future work**

## 8. Challenges *500 words* 

- **Discuss main challenges encountered while working on the project

## 9. Reproducing 

- **Sequence of steps required for someone else to reproduce our results**

### 9.1 Software Requirements and Dependencies

### 9.2 Repository Setup

### 9.3 Data Access and Acquisition

### 9.4 Workflow Automation and Provenance

### 9.5 Execution Instructions

### 9.6 Expected Outputs and Verification

### 9.7 Software Licensing 


## 10. References 

- **Formatted citations for any papers, datasets, or software used in the project**

### 10.1 Data Sources

### 10.2 Software Used

### 10.3 Other References
