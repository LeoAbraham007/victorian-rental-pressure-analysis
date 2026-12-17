import pandas as pd

rent_all = pd.read_csv("C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_market_clean.csv")
population_clean = pd.read_csv("C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/victoria_population_clean.csv")
affordability_all = pd.read_csv("C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_affordability_clean.csv")

rent_annual = rent_all[
    (rent_all["Dwelling_Type"] == "All properties")
    & (rent_all["Quarter_Number"] == 2)
    & (rent_all["Year"].between(2020, 2025))
].copy()

print("rent_annual.shape:", rent_annual.shape)
print(rent_annual["LGA"].nunique())
print(rent_annual["Year"].nunique())

print(
    "Duplicate LGA-Year rent rows:",
    rent_annual.duplicated(
        subset=["LGA", "Year"]
    ).sum()
)

housing_analysis = rent_annual.merge(
    population_clean,
    on=["LGA", "Year"],
    how="left",
    validate="one_to_one"
)

housing_analysis_check = rent_annual.merge(
    population_clean,
    on=["LGA", "Year"],
    how="left",
    validate="one_to_one",
    indicator=True
)

print(
    housing_analysis_check["_merge"]
    .value_counts()
)

print(housing_analysis.head())






housing_analysis = housing_analysis.sort_values(
    ["LGA", "Year"]
).reset_index(drop=True)

housing_analysis["Rent_Growth_Pct"] = (
    housing_analysis
    .groupby("LGA")["Median_Rent"]
    .pct_change()
    * 100
)

print(housing_analysis)

melbourne_analysis = housing_analysis[
    housing_analysis["LGA"] == "Melbourne"
]

print(
    melbourne_analysis[
        [
            "Year",
            "Median_Rent",
            "Rent_Growth_Pct",
            "Population",
            "Population_Growth_Pct"
        ]
    ]
)

print(
    housing_analysis[
        [
            "Median_Rent",
            "Rent_Growth_Pct",
            "Population",
            "Population_Growth_Pct",
            "Population_Density"
        ]
    ].describe()
)

analysis_2025 = housing_analysis[
    housing_analysis["Year"] == 2025
].copy()
print(analysis_2025.shape)

print(
    analysis_2025[
        ["LGA", "Median_Rent"]
    ]
    .sort_values(
        "Median_Rent",
        ascending=False
    )
    .head(10)
)

print(
    analysis_2025[
        ["LGA", "Rent_Growth_Pct"]
    ]
    .sort_values(
        "Rent_Growth_Pct",
        ascending=False
    )
    .head(10)
)

print(
    analysis_2025[
        ["LGA", "Population_Growth_Pct"]
    ]
    .sort_values(
        "Population_Growth_Pct",
        ascending=False
    )
    .head(10)
)

correlation = analysis_2025[
    "Population_Growth_Pct"
].corr(
    analysis_2025["Rent_Growth_Pct"]
)

print(
    "Correlation between population growth and rent growth:",
    correlation
)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

plt.scatter(
    analysis_2025["Population_Growth_Pct"],
    analysis_2025["Rent_Growth_Pct"]
)

plt.xlabel("Population Growth (%)")
plt.ylabel("Rent Growth (%)")
plt.title(
    "Population Growth vs Rent Growth by Victorian LGA — 2025"
)

plt.axhline(0)
plt.axvline(0)

plt.tight_layout()
#plt.show()

start_2020 = housing_analysis[
    housing_analysis["Year"] == 2020
][
    ["LGA", "Region", "Median_Rent", "Population"]
].copy()

start_2020 = start_2020.rename(
    columns={
        "Median_Rent": "Rent_2020",
        "Population": "Population_2020"
    }
)

end_2025 = housing_analysis[
    housing_analysis["Year"] == 2025
][
    [
        "LGA",
        "Median_Rent",
        "Population",
        "Population_Density"
    ]
].copy()

end_2025 = end_2025.rename(
    columns={
        "Median_Rent": "Rent_2025",
        "Population": "Population_2025"
    }
)

growth_2020_2025 = start_2020.merge(
    end_2025,
    on="LGA",
    how="inner",
    validate="one_to_one"
)

print(growth_2020_2025.shape)

growth_2020_2025["Rent_Growth_2020_2025_Pct"] = (
    (
        growth_2020_2025["Rent_2025"]
        - growth_2020_2025["Rent_2020"]
    )
    / growth_2020_2025["Rent_2020"]
    * 100
)

growth_2020_2025["Population_Growth_2020_2025_Pct"] = (
    (
        growth_2020_2025["Population_2025"]
        - growth_2020_2025["Population_2020"]
    )
    / growth_2020_2025["Population_2020"]
    * 100
)

print(
    growth_2020_2025[
        [
            "LGA",
            "Rent_2020",
            "Rent_2025",
            "Rent_Growth_2020_2025_Pct"
        ]
    ]
    .sort_values(
        "Rent_Growth_2020_2025_Pct",
        ascending=False
    )
    .head(10)
)

print(
    growth_2020_2025[
        [
            "LGA",
            "Population_2020",
            "Population_2025",
            "Population_Growth_2020_2025_Pct"
        ]
    ]
    .sort_values(
        "Population_Growth_2020_2025_Pct",
        ascending=False
    )
    .tail(10)
)

print(
    growth_2020_2025[
        [
            "LGA",
            "Population_2020",
            "Population_2025",
            "Population_Growth_2020_2025_Pct"
        ]
    ]
    .sort_values(
        "Population_Growth_2020_2025_Pct",
        ascending=False
    )
    .head(10)
)

long_term_corr = growth_2020_2025[
    "Population_Growth_2020_2025_Pct"
].corr(
    growth_2020_2025[
        "Rent_Growth_2020_2025_Pct"
    ]
)

print(
    "2020–2025 population vs rent growth correlation:",
    long_term_corr
)

plt.figure(figsize=(10, 6))

plt.scatter(
    growth_2020_2025[
        "Population_Growth_2020_2025_Pct"
    ],
    growth_2020_2025[
        "Rent_Growth_2020_2025_Pct"
    ]
)

plt.xlabel("Population Growth 2020–2025 (%)")
plt.ylabel("Rent Growth 2020–2025 (%)")

plt.title(
    "Population Growth vs Rent Growth by Victorian LGA — 2020 to 2025"
)

plt.axhline(0)
plt.axvline(0)

plt.tight_layout()
#plt.show()

print(
    growth_2020_2025[
        [
            "LGA",
            "Rent_2020",
            "Rent_2025",
            "Rent_Growth_2020_2025_Pct"
        ]
    ]
    .sort_values(
        "Rent_Growth_2020_2025_Pct",
        ascending=False
    )
    .tail(5)
)

affordability_annual = affordability_all[
    (affordability_all["Bedroom_Group"] == "All properties")
    & (affordability_all["Quarter_Number"] == 2)
    & (affordability_all["Year"].between(2020, 2025))
].copy()

print(affordability_annual.shape)

print(
    "Unique LGAs:",
    affordability_annual["LGA"].nunique()
)

print(
    "Unique years:",
    affordability_annual["Year"].nunique()
)

print(
    "Duplicate LGA-Year rows:",
    affordability_annual.duplicated(
        subset=["LGA", "Year"]
    ).sum()
)

affordability_annual = affordability_annual[
    [
        "LGA",
        "Year",
        "Affordable_Count",
        "Affordable_Percent"
    ]
]

housing_full = housing_analysis.merge(
    affordability_annual,
    on=["LGA", "Year"],
    how="left",
    validate="one_to_one",
    indicator=True
)
print(
    housing_full["_merge"]
    .value_counts()
)
housing_full = housing_full.drop(
    columns="_merge"
)

affordability_2025 = housing_full[
    housing_full["Year"] == 2025
].copy()

print(
    affordability_2025[
        [
            "LGA",
            "Median_Rent",
            "Affordable_Percent"
        ]
    ]
    .sort_values("Affordable_Percent")
    .head(10)
)

aff_2020 = housing_full[
    housing_full["Year"] == 2020
][
    ["LGA", "Affordable_Percent"]
].copy()

aff_2020 = aff_2020.rename(
    columns={
        "Affordable_Percent": "Affordable_Percent_2020"
    }
)

aff_2025 = housing_full[
    housing_full["Year"] == 2025
][
    ["LGA", "Affordable_Percent"]
].copy()

aff_2025 = aff_2025.rename(
    columns={
        "Affordable_Percent": "Affordable_Percent_2025"
    }
)

aff_change = aff_2020.merge(
    aff_2025,
    on="LGA",
    validate="one_to_one"
)

aff_change["Affordability_Change_PP"] = (
    (
        aff_change["Affordable_Percent_2025"]
        - aff_change["Affordable_Percent_2020"]
    )
    * 100
)

print(
    aff_change[
        [
            "LGA",
            "Affordable_Percent_2020",
            "Affordable_Percent_2025",
            "Affordability_Change_PP"
        ]
    ]
    .sort_values("Affordability_Change_PP")
    .head(10)
)

pressure_analysis = growth_2020_2025.merge(
    aff_change,
    on="LGA",
    validate="one_to_one"
)

print(pressure_analysis.shape)
print(pressure_analysis.head(5))


core_metrics = [
    "Rent_2025",
    "Rent_Growth_2020_2025_Pct",
    "Affordable_Percent_2025",
    "Affordability_Change_PP"
]

print(
    pressure_analysis[core_metrics]
    .isna()
    .sum()
)

pressure_analysis["Score_Eligible"] = (
    pressure_analysis[core_metrics]
    .notna()
    .all(axis=1)
)

print(
    pressure_analysis["Score_Eligible"]
    .value_counts()
)

print(
    pressure_analysis.loc[
        ~pressure_analysis["Score_Eligible"],
        ["LGA"] + core_metrics
    ]
)

eligible = pressure_analysis[
    pressure_analysis["Score_Eligible"]
].copy()

eligible["Rent_Level_Score"] = (
    eligible["Rent_2025"]
    .rank(pct=True)
)

eligible["Rent_Growth_Score"] = (
    eligible["Rent_Growth_2020_2025_Pct"]
    .rank(pct=True)
)

eligible["Affordability_Level_Score"] = (
    (-eligible["Affordable_Percent_2025"])
    .rank(pct=True)
)

eligible["Affordability_Change_Score"] = (
    (-eligible["Affordability_Change_PP"])
    .rank(pct=True)
)

eligible["Rental_Pressure_Score"] = (
    eligible[
        [
            "Rent_Level_Score",
            "Rent_Growth_Score",
            "Affordability_Level_Score",
            "Affordability_Change_Score"
        ]
    ]
    .mean(axis=1)
)

eligible["Rental_Pressure_Score"] = (
    eligible["Rental_Pressure_Score"]
    * 100
)

eligible["Pressure_Rank"] = (
    eligible["Rental_Pressure_Score"]
    .rank(
        ascending=False,
        method="min"
    )
    .astype(int)
)

top_pressure = (
    eligible[
        [
            "Pressure_Rank",
            "LGA",
            "Region",
            "Rent_2025",
            "Rent_Growth_2020_2025_Pct",
            "Affordable_Percent_2025",
            "Affordability_Change_PP",
            "Rental_Pressure_Score"
        ]
    ]
    .sort_values("Pressure_Rank")
    .head(15)
)

print(top_pressure)

eligible["Pressure_Band"] = pd.qcut(
    eligible["Rental_Pressure_Score"],
    q=4,
    labels=[
        "Lower Pressure",
        "Moderate Pressure",
        "High Pressure",
        "Very High Pressure"
    ]
)

low_pressure = (
    eligible[
        [
            "Pressure_Rank",
            "LGA",
            "Region",
            "Rent_2025",
            "Rent_Growth_2020_2025_Pct",
            "Affordable_Percent_2025",
            "Affordability_Change_PP",
            "Rental_Pressure_Score"
        ]
    ]
    .sort_values("Pressure_Rank")
    .tail(10)
)

print(low_pressure)

print(eligible["Pressure_Band"].value_counts())

eligible["Alternative_Pressure_Score"] = (
      eligible["Rent_Level_Score"] * 0.20
    + eligible["Rent_Growth_Score"] * 0.20
    + eligible["Affordability_Level_Score"] * 0.30
    + eligible["Affordability_Change_Score"] * 0.30
) * 100

eligible["Alternative_Rank"] = (
    eligible["Alternative_Pressure_Score"]
    .rank(
        ascending=False,
        method="min"
    )
    .astype(int)
)

eligible["Rank_Change"] = (
    eligible["Pressure_Rank"]
    - eligible["Alternative_Rank"]
)

comparison = eligible[
    [
        "LGA",
        "Pressure_Rank",
        "Rental_Pressure_Score",
        "Alternative_Rank",
        "Alternative_Pressure_Score",
        "Rank_Change"
    ]
].sort_values("Alternative_Rank")

print(comparison.head(15))

print(
    comparison
    .sort_values(
        "Rank_Change",
        ascending=False
    )
    .head(10)
)

print(
    comparison
    .sort_values("Rank_Change")
    .head(10)
)

score_correlation = eligible[
    "Rental_Pressure_Score"
].corr(
    eligible["Alternative_Pressure_Score"]
)

print(
    "Score correlation:",
    score_correlation
)

pressure_export = eligible[
    [
        "LGA",
        "Region",
        "Rent_2020",
        "Rent_2025",
        "Rent_Growth_2020_2025_Pct",
        "Population_2020",
        "Population_2025",
        "Population_Growth_2020_2025_Pct",
        "Affordable_Percent_2020",
        "Affordable_Percent_2025",
        "Affordability_Change_PP",
        "Rental_Pressure_Score",
        "Pressure_Rank",
        "Pressure_Band"
    ]
].copy()

pressure_export.to_csv(
    "C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_pressure_scores.csv",
    index=False
)