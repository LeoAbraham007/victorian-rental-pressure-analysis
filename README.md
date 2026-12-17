# Victorian Rental Pressure & Affordability Analysis

An end-to-end data analytics project examining rental pressure, affordability and population trends across Victorian Local Government Areas (LGAs).

The project combines official Victorian Government and Australian Bureau of Statistics data and uses **Python, MySQL and Power BI** to clean, analyse, model and visualise rental-market conditions across Victoria.

---

## Dashboard Preview

### Rental Pressure Overview

![Victorian Rental Pressure Overview](images/dashboard_overview.png)

### Rent & Affordability Trends

![Rent and Affordability Trends](images/dashboard_trends.png)

### LGA Detail

![LGA Detail Dashboard](images/dashboard_lga_detail.png)

---

## Project Objective

Rental pressure cannot be understood from median rent alone.

An LGA may have:

- high current rents,
- rapidly increasing rents,
- poor rental affordability,
- deteriorating affordability,
- or a combination of these factors.

This project was designed to answer:

- Which Victorian LGAs are experiencing the greatest rental pressure?
- How have rents changed between 2020 and 2025?
- Which LGAs experienced the largest deterioration in rental affordability?
- Are the most expensive LGAs also the fastest-growing rental markets?
- Is population growth associated with stronger rent growth?
- Which Victorian regions contain the greatest concentration of high-pressure LGAs?

---

## Tools & Technologies

### Python

Used for:

- data inspection
- cleaning
- reshaping
- dataset integration
- exploratory analysis
- correlation analysis
- Rental Pressure Score development
- sensitivity analysis

Libraries:

- `pandas`
- `matplotlib`
- `openpyxl`

### MySQL

Used to build an analytical database and perform stakeholder-oriented analysis using:

- joins
- conditional aggregation
- `CASE`
- CTEs
- window functions
- `DENSE_RANK()`
- `LAG()`

### Power BI

Used for:

- star-schema modelling
- Power Query transformations
- DAX measures
- time intelligence
- interactive filtering
- drill-down analysis
- dashboard development

---

## Data Sources

The project uses official public datasets from two primary sources.

### Homes Victoria

Rental Report data including:

- quarterly median rents by Local Government Area
- number of new rental lettings
- dwelling type
- affordable rental dwellings
- affordability percentage
- bedroom group

Rental data extends through **June 2026**.

### Australian Bureau of Statistics

Data by Region population information including:

- estimated resident population
- annual population change
- population growth
- population density

The core integrated analysis uses population data from **2020 to 2025**.

Raw source Excel files are not stored in this repository. See [`data/raw/README.md`](data/raw/README.md) for source details.

---

## Data Preparation

### Rental Market Data

The original rental workbook was published in a wide format with approximately 220 columns.

The data was transformed into a long analytical structure with the grain:

> **One LGA × One Quarter × One Dwelling Type**

Final rental-market dataset:

- **79 Victorian LGAs**
- **109 quarters**
- **7 dwelling types**
- **60,277 rows**

Missing and suppressed source observations were retained as missing values rather than converted to zero.

---

### Rental Affordability Data

The affordability workbook was reshaped to the grain:

> **One LGA × One Quarter × One Bedroom Group**

Final affordability dataset:

- **79 LGAs**
- **106 quarters**
- **5 bedroom groups**
- **41,870 rows**

Affordable percentages were retained as proportions between 0 and 1.

---

### Population Data

ABS Local Government Area data was filtered to Victoria and the project period.

Several naming differences between ABS and Homes Victoria were standardised before joining the datasets.

Examples included:

- `Bayside (Vic.)` → `Bayside`
- `Colac Otway` → `Colac-Otway`
- `Kingston (Vic.)` → `Kingston`
- `Latrobe (Vic.)` → `Latrobe`
- `Moreland` → `Merri-bek`
- `Mornington Peninsula` → `Mornington Penin'a`

After standardisation, all **79 Victorian council LGAs** matched successfully.

---

## Exploratory Analysis

One hypothesis investigated was:

> LGAs experiencing stronger population growth may also experience stronger rental growth.

The data did not support a positive relationship.

Observed correlations between population growth and rent growth were approximately:

- **2025 annual correlation:** `-0.19`
- **2020–2025 cumulative correlation:** `-0.30`

This suggested that population growth alone did not explain differences in rental growth across Victorian LGAs.

Population growth was therefore retained as contextual information rather than included in the Rental Pressure Score.

---

## Rental Pressure Framework

To compare rental-market pressure across LGAs, an analyst-designed Rental Pressure Score was developed.

The score combines four components:

| Component | Weight |
|---|---:|
| June 2025 median rent level | 25% |
| Rent growth from 2020 to 2025 | 25% |
| June 2025 rental affordability | 25% |
| Change in affordability from 2020 to 2025 | 25% |

Each component was converted into a percentile score before aggregation.

For affordability measures, lower affordability and greater deterioration were treated as higher pressure.

The final score ranges comparatively from lower to higher rental pressure.

> **Important:** The Rental Pressure Score is an analyst-designed decision-support measure. It is not an official Victorian Government index.

---

## Sensitivity Analysis

An alternative weighting model was tested:

| Component | Alternative Weight |
|---|---:|
| Rent level | 20% |
| Rent growth | 20% |
| Current affordability | 30% |
| Affordability deterioration | 30% |

The correlation between the original and alternative pressure scores was approximately:

**0.997**

This indicated that the overall ranking was highly stable under a reasonable change in weighting assumptions.

The equal-weight model was retained because it was simpler and more transparent.

---

## Key Findings

### Cardinia ranked highest for rental pressure

Cardinia recorded:

- Rental Pressure Score: **81.09**
- Pressure Rank: **1**
- June 2025 median rent: **$560**
- 2020–2025 rent growth: **53.4%**
- June 2025 affordable rental share: **5.1%**
- affordability deterioration: **-28.6 percentage points**

---

### Wodonga ranked second

Wodonga recorded:

- rent growth of approximately **63.1%**
- affordability deterioration of approximately **34 percentage points**

This demonstrates that high rental pressure was not limited to metropolitan Melbourne.

---

### Southern Metro had the highest regional pressure

Southern Metro recorded an average Rental Pressure Score of approximately:

**66.8**

All ten scored Southern Metro LGAs were classified as either:

- High Pressure
- Very High Pressure

Eastern Metro was also highly concentrated in the upper pressure categories.

---

### Fastest rent growth was not concentrated in the most expensive LGAs

Between June 2020 and June 2025, some of the strongest percentage rent increases occurred in:

| LGA | Rent Growth |
|---|---:|
| West Wimmera | 69.7% |
| Moyne | 68.3% |
| Loddon | 66.7% |
| Hindmarsh | 63.2% |
| Wodonga | 63.1% |

This illustrates the importance of separating:

> **rent level** from **rent growth**

An LGA can have relatively low rent but still experience rapid rental inflation.

---

### Strathbogie experienced the largest affordability deterioration

Affordable rental share declined from approximately:

**63.3% → 22.2%**

between June 2020 and June 2025.

This represents a deterioration of:

**41.1 percentage points**

---

### Population growth did not automatically imply high rental pressure

Melton recorded approximately **5.79% population growth in 2025**, the highest among the analysed LGAs.

However, Melton ranked only **73rd** in the Rental Pressure framework.

By comparison, Cardinia and Casey combined relatively strong population growth with very high rental pressure.

This reinforces that rental-market pressure is influenced by multiple factors and should not be inferred from population growth alone.

---

## SQL Analysis

The processed datasets were loaded into a MySQL analytical database containing four primary tables:

- `rental_market`
- `rental_affordability`
- `population`
- `rental_pressure`

SQL analysis addressed:

1. Highest-pressure LGAs
2. Regional rental-pressure comparisons
3. 2020–2025 rent growth
4. Affordability deterioration
5. Population growth versus rental pressure
6. Top three LGAs within each region using `DENSE_RANK()`
7. Annual rent growth using `LAG()`

The MySQL row counts were reconciled against the Python outputs to validate the pipeline.

---

## Power BI Data Model

The Power BI report uses a star-schema structure.

Dimension tables:

- `DimLGA`
- `DimDate`

Fact tables:

- `FactRentalMarket`
- `FactAffordability`
- `FactPopulation`

The Rental Pressure Score, rank and pressure band were incorporated into `DimLGA`.

Relationships were configured as:

> **Dimension 1 → many Fact**

with single-direction filtering.

---

## Power BI Dashboard

The report contains three analytical pages.

### 1. Rental Pressure Overview

Answers:

> **Where is rental pressure concentrated?**

Includes:

- average LGA median rent
- average affordable share
- average pressure score
- number of Very High Pressure LGAs
- new rental lettings
- highest-pressure LGAs
- regional pressure comparison
- pressure-band distribution
- rent versus affordability scatter analysis

---

### 2. Rent & Affordability Trends

Answers:

> **How have rental conditions changed over time?**

Includes:

- quarterly median-rent trends
- rental-affordability trends
- largest 2020–2025 rent increases
- largest affordability deterioration
- regional filtering
- individual LGA exploration

---

### 3. LGA Detail

Answers:

> **What is happening within an individual LGA?**

Includes:

- pressure score
- pressure rank
- pressure band
- June 2025 rent
- long-term rent growth
- June 2025 affordability
- median-rent trend
- affordability trend
- rent by dwelling type
- affordability by bedroom group
- population trend

---

## Repository Structure

```text
victorian-rental-pressure-analysis/
│
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       ├── rental_market_clean.csv
│       ├── rental_affordability_clean.csv
│       ├── victoria_population_clean.csv
│       └── rental_pressure_scores.csv
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── affordability_cleaning.py
│   ├── abs_cleaning.py
│   └── data_preparation.py
│
├── sql/
│   └── victorian_rental_analysis.sql
│
├── powerbi/
│   └── Victorian_Rental_Pressure_Analysis.pbix
│
├── images/
│   ├── dashboard_overview.png
│   ├── dashboard_trends.png
│   └── dashboard_lga_detail.png
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Reproducing the Analysis

### 1. Clone the repository

```bash
git clone https://github.com/LeoAbraham007/victorian-rental-pressure-analysis.git
cd victorian-rental-pressure-analysis
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the raw source files

Place the official source workbooks in:

```text
data/raw/
```

using the filenames documented in `data/raw/README.md`.

### 4. Run the Python scripts

Run in this order:

```bash
python notebooks/01_data_understanding.py
python notebooks/affordability_cleaning.py
python notebooks/abs_cleaning.py
python notebooks/data_preparation.py
```

These scripts generate the processed datasets used by MySQL and Power BI.

Processed datasets are also included in this repository for inspection.

### 5. Load the MySQL database

Run the MySQL client from the repository root with local file loading enabled.

Example:

```bash
mysql --local-infile=1 -u root -p
```

Then execute:

```sql
SOURCE sql/victorian_rental_analysis.sql;
```

The SQL script creates the database, tables, imports the processed CSV files and runs the analytical queries.

### 6. Open the Power BI report

Open:

```text
powerbi/Victorian_Rental_Pressure_Analysis.pbix
```

---

## Limitations

This project has several important limitations.

- The Rental Pressure Score is an analyst-designed comparative index and is not an official government measure.
- The analysis uses aggregated LGA-level data and cannot be interpreted as household-level outcomes.
- Correlation does not establish causation.
- Some source observations were suppressed or unavailable, particularly for specific dwelling types in smaller LGAs.
- Missing source observations were preserved rather than artificially imputed.
- Rental affordability follows the definition provided by the source dataset and should be interpreted within that methodology.
- The model does not currently include income, vacancy rates, housing supply, employment or migration indicators.

---

## Future Improvements

Potential extensions include:

- household income data
- vacancy-rate data
- building approvals and housing supply
- migration measures
- employment-market indicators
- geographic distance to Melbourne CBD
- interactive geographic mapping
- automated data-refresh pipelines
- additional affordability measures

These variables could help explain why rental pressure differs between locations.

---

## Skills Demonstrated

This project demonstrates practical experience in:

- data cleaning
- wide-to-long transformation
- data validation
- multi-source data integration
- exploratory data analysis
- correlation analysis
- analytical framework design
- sensitivity analysis
- SQL querying
- window functions
- dimensional modelling
- DAX
- Power BI dashboard development
- analytical storytelling
- communicating limitations and uncertainty