Victorian Rental Pressure & Affordability Analysis

Project Overview

This project analyses rental market pressure and affordability across Victorian Local Government Areas (LGAs) using official Victorian Government and Australian Bureau of Statistics data.

The objective was to identify where rental pressure is concentrated, understand how rental conditions have changed over time, explore whether population growth is associated with rent growth, and develop an interactive Power BI dashboard that supports geographic and temporal analysis.

The project combines rental market, rental affordability and population data using Python, MySQL and Power BI.

Business Problem

Rental conditions vary substantially across Victoria. Looking only at median rent does not provide a complete picture of housing pressure.

This analysis was designed to answer questions such as:

Which Victorian LGAs are experiencing the greatest rental pressure?

How have rents changed between 2020 and 2025?

Which LGAs experienced the largest deterioration in rental affordability?

Are the most expensive LGAs also the fastest-growing rental markets?

Is population growth associated with stronger rent growth?

Which broader Victorian regions contain the greatest concentration of high-pressure LGAs?

Data Sources

The project uses official public datasets from:

Homes Victoria

Quarterly rental-market data by Local Government Area, including:

Median weekly rent

Number of new rental lettings

Dwelling type

Rental affordability

Bedroom group

Rental data extends through June 2026.

Australian Bureau of Statistics

Local Government Area population data including:

Estimated resident population

Annual population change

Annual population growth

Population density

The core population/rental comparison uses 2020–2025 data.

Tools & Technologies

Python

Pandas

Matplotlib

Used for data inspection, cleaning, reshaping, integration, exploratory analysis and creation of the Rental Pressure Score.

MySQL

Used to build an analytical database and perform stakeholder-oriented analysis using:

CTEs

Conditional aggregation

Joins

CASE expressions

Window functions

DENSE_RANK()

LAG()

Power BI

Used for:

Star-schema modelling

DAX measures

Time intelligence

Interactive filtering

Multi-page dashboard development

Data Cleaning & Preparation

The original Victorian rental datasets were published in wide Excel format, with separate columns for every quarter and metric.

The rental dataset was transformed from approximately 220 columns into a long analytical structure where the grain became:

One LGA × One Quarter × One Dwelling Type

The final rental market dataset contained:

79 Victorian LGAs

109 quarters

7 dwelling types

60,277 rows

The rental affordability dataset was similarly reshaped to:

One LGA × One Quarter × One Bedroom Group

The final affordability dataset contained:

79 LGAs

106 quarters

5 bedroom groups

41,870 rows

Missing or suppressed source values were preserved as missing values rather than converted to zero.

LGA naming differences between Victorian Government and ABS datasets were explicitly standardised before joining the datasets.

All 79 council LGAs were successfully matched.

Exploratory Analysis

One hypothesis investigated was:

LGAs experiencing stronger population growth may also experience stronger rent growth.

The analysis did not support a positive relationship.

The correlation between population growth and rent growth was approximately:

2025 annual relationship: −0.19

2020–2025 cumulative relationship: −0.30

This suggests that population growth alone does not explain differences in rental growth across Victorian LGAs.

Population growth was therefore retained as contextual information rather than included in the final Rental Pressure Score.

Rental Pressure Framework

To provide a broader measure of rental pressure than median rent alone, an analyst-designed Rental Pressure Score was developed.

The score combines four equally weighted components:

Current median rent level — 25%

Rent growth from 2020 to 2025 — 25%

Current rental affordability — 25%

Change in rental affordability from 2020 to 2025 — 25%

Each metric was converted to a percentile rank before being combined so that variables with different units and scales could be compared consistently.

The score is intended as a comparative decision-support measure and is not an official Victorian Government index.

Sensitivity Analysis

An alternative weighting model placed greater emphasis on affordability:

Rent level — 20%

Rent growth — 20%

Current affordability — 30%

Affordability deterioration — 30%

The original and alternative pressure scores had a correlation of approximately 0.997, suggesting that the overall ranking was highly stable under this reasonable change in weighting assumptions.

Key Findings

Cardinia ranked highest under the Rental Pressure framework

Cardinia recorded:

Rental Pressure Score: 81.09

Pressure Rank: 1

June 2025 median weekly rent: $560

2020–2025 rent growth: 53.4%

June 2025 affordable rental share: 5.1%

Affordability deterioration: −28.6 percentage points

Wodonga ranked second

Wodonga experienced:

Rent growth of approximately 63.1%

Affordability deterioration of approximately 34 percentage points

This demonstrates that rental pressure is not limited to Melbourne metropolitan LGAs.

Southern Metro showed the highest regional pressure

Southern Metro recorded an average Rental Pressure Score of approximately 66.8.

All ten scored Southern Metro LGAs were classified as either:

High Pressure

Very High Pressure

Fastest rent growth was not concentrated in the most expensive LGAs

Between June 2020 and June 2025:

West Wimmera rent increased approximately 69.7%

Moyne increased approximately 68.3%

Loddon increased approximately 66.7%

These LGAs were not necessarily the locations with the highest absolute rents.

This demonstrates the importance of analysing both price level and percentage growth.

Strathbogie experienced the largest affordability deterioration

Affordable rental share declined from approximately:

63.3% → 22.2%

between June 2020 and June 2025.

This represents a deterioration of approximately:

41.1 percentage points

Population growth did not automatically imply high rental pressure

Melton recorded the highest 2025 population growth among the analysed LGAs at approximately 5.79%, but ranked only 73rd in the Rental Pressure framework.

By comparison, Cardinia and Casey combined relatively strong population growth with very high rental pressure.

SQL Analysis

The processed datasets were loaded into a MySQL analytical database containing:

rental_market

rental_affordability

population

rental_pressure

SQL analysis included:

Top rental-pressure LGAs

Regional pressure comparisons

Long-term rent growth

Affordability deterioration

Population-growth comparisons

Regional ranking with DENSE_RANK()

Year-over-year rent growth using LAG()

The MySQL row counts were reconciled against the Python outputs to validate the data pipeline.

Power BI Dashboard

## Dashboard Preview

### Victorian Rental Pressure Overview
![Victorian Rental Pressure Overview](images/dashboard_overview.png)

### Rent & Affordability Trends
![Rent and Affordability Trends](images/dashboard_trends.png)

### LGA Detail
![LGA Detail Dashboard](images/dashboard_lga_detail.png)

The final Power BI report contains three analytical pages.

1. Victorian Rental Pressure Overview

Answers:

Where is rental pressure concentrated?

Includes:

Rental pressure KPIs

Highest-pressure LGAs

Regional pressure comparison

Pressure-band distribution

Rent vs affordability scatter analysis

2. Rent & Affordability Trends

Answers:

How have rental conditions changed over time?

Includes:

Quarterly rent trends

Quarterly affordability trends

Largest long-term rent increases

Largest affordability deterioration

Region and LGA exploration

3. LGA Detail

Answers:

What is happening within an individual LGA?

Includes:

Pressure score and rank

Current rent and affordability

Long-term rent growth

Rental trend

Affordability trend

Rent by dwelling type

Affordability by bedroom group

Population trend

Project Structure

Victorian_Rental_Pressure_Project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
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
├── README.md
└── requirements.txt

Limitations

The Rental Pressure Score is an analyst-designed comparative index and should not be interpreted as an official measure of housing stress.

The analysis uses LGA-level aggregated statistics, meaning relationships observed at LGA level cannot be interpreted as individual household outcomes.

Correlation between variables such as population growth and rent growth does not establish causation.

Some source observations were unavailable or suppressed, particularly for specific dwelling types in smaller LGAs. These values were retained as missing rather than artificially imputed.

The affordability metric follows the definition used by the source dataset and should be interpreted within that methodology.

Future Improvements

Potential extensions include:

Income and household-income data

Rental vacancy rates

Housing supply and construction approvals

Distance from Melbourne CBD

Migration measures

Employment-market indicators

Geographic mapping

Automated data-refresh pipelines

These additional variables could help provide further context around why rental pressure differs between locations.