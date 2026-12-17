import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

abs_file = RAW_DIR / "14100DO0001_2011-25.xlsx"

population_raw = pd.read_excel(
    abs_file,
    sheet_name="Table 2",
    header=6,
    usecols=[
        "Code",
        "Label",
        "Year",
        "Estimated resident population (no.)",
        "Population density (persons/km2)"
    ]
)

print(population_raw.head())
print(population_raw.shape)
print(population_raw.dtypes)

population_raw = population_raw.rename(
    columns={
        "Code": "LGA_Code",
        "Label": "LGA",
        "Estimated resident population (no.)": "Population",
        "Population density (persons/km2)": "Population_Density"
    }
)

print(population_raw.head())

population_raw["LGA_Code"] = (
    population_raw["LGA_Code"]
    .astype(str)
)

population_vic = population_raw[
    population_raw["LGA_Code"].str.startswith("2")
].copy()

print("Population shape after filtering to the 79 LGAs:", population_vic.shape)
print("Unique Population LGAs:", population_vic["LGA"].unique())
print("Unique Victorian LGAs:", population_vic["LGA"].nunique())

print(
    population_vic["Year"]
    .sort_values()
    .unique()
)

print(
    population_vic
    .groupby("Year")["Population"]
    .count()
)

population_vic = population_vic[
    population_vic["Year"].between(2020, 2025)
].copy()

print(population_vic.shape)
print(population_vic["Year"].unique())
print(population_vic["LGA"].nunique())

population_vic["Population"] = pd.to_numeric(
    population_vic["Population"],
    errors="coerce"
)

population_vic["Population_Density"] = pd.to_numeric(
    population_vic["Population_Density"],
    errors="coerce"
)

print(population_vic.isna().sum())

rent_all = pd.read_csv(
    PROCESSED_DIR / "rental_market_clean.csv"
)

rent_lgas = set(rent_all["LGA"].unique())
population_lgas = set(population_vic["LGA"].unique())

only_in_rent = rent_lgas - population_lgas
only_in_population = population_lgas - rent_lgas

print("Only in rent:")
print(only_in_rent)

print("\nOnly in population:")
print(only_in_population)

population_vic["LGA_Source"] = population_vic["LGA"]

lga_name_mapping = {
    "Bayside (Vic.)": "Bayside",
    "Colac Otway": "Colac-Otway",
    "Kingston (Vic.)": "Kingston",
    "Latrobe (Vic.)": "Latrobe",
    "Moreland": "Merri-bek",
    "Mornington Peninsula": "Mornington Penin'a"
}

population_vic["LGA"] = (
    population_vic["LGA"]
    .replace(lga_name_mapping)
)

valid_lgas = rent_all["LGA"].unique()

population_vic = population_vic[
    population_vic["LGA"].isin(valid_lgas)
].copy()

print(
    "Unique population LGAs:",
    population_vic["LGA"].nunique()
)

rent_lgas = set(rent_all["LGA"].unique())
population_lgas = set(population_vic["LGA"].unique())

only_in_rent = rent_lgas - population_lgas
only_in_population = population_lgas - rent_lgas

print("Only in rent:", only_in_rent)
print("Only in population:", only_in_population)

print(population_vic.shape)

population_duplicates = population_vic.duplicated(
    subset=["LGA", "Year"]
).sum()

print(
    "Duplicate LGA-Year rows:",
    population_duplicates
)

population_vic["Year"] = (
    population_vic["Year"]
    .astype(int)
)

print(population_vic.dtypes)

population_vic = population_vic.sort_values(
    ["LGA", "Year"]
).reset_index(drop=True)

population_vic["Population_Change"] = (
    population_vic
    .groupby("LGA")["Population"]
    .diff()
)

population_vic["Population_Growth_Pct"] = (
    population_vic
    .groupby("LGA")["Population"]
    .pct_change()
    * 100
)

melbourne_population = population_vic[
    population_vic["LGA"] == "Melbourne"
]

print("First few population-growth results for Melbourne",
    melbourne_population[
        [
            "Year",
            "Population",
            "Population_Change",
            "Population_Growth_Pct",
            "Population_Density"
        ]
    ]
)

population_clean = population_vic[
    [
        "LGA_Code",
        "LGA",
        "LGA_Source",
        "Year",
        "Population",
        "Population_Change",
        "Population_Growth_Pct",
        "Population_Density"
    ]
].copy()

population_clean.to_csv(
    PROCESSED_DIR / "victoria_population_clean.csv",
    index=False
)