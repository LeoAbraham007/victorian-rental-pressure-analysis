import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

affordable_file = RAW_DIR / "Affordable rental dwellings by Local Government Area - June Quarter 2026.xlsx"
excel_file = pd.ExcelFile(affordable_file)

#print(excel_file.sheet_names)

affordable_raw = pd.read_excel(
    affordable_file,
    sheet_name="All properties",
    header=None
)

print(affordable_raw.head())
print(affordable_raw.shape)
print(affordable_raw.columns.tolist())
print(affordable_raw.info())
print(affordable_raw.isna().sum())

new_columns = ["LGA"]

for col in range(1, affordable_raw.shape[1]):
    quarter = affordable_raw.iloc[1, col]
    metric = affordable_raw.iloc[2, col]

    new_columns.append(f"{quarter}_{metric}")

print(new_columns[:10])
print(len(new_columns))

affordable_clean = affordable_raw.iloc[3:].copy()
affordable_clean.columns = new_columns
affordable_clean = affordable_clean.reset_index(drop=True)

print(affordable_clean.head())
print(affordable_clean.shape)

rent_all = pd.read_csv(
    PROCESSED_DIR / "rental_market_clean.csv"
)

valid_lgas = rent_all["LGA"].unique()

affordable_df = affordable_clean[affordable_clean["LGA"].isin(valid_lgas)].copy()

print(affordable_df.shape)
print(affordable_df["LGA"].nunique())

affordable_melted = affordable_df.melt(
    id_vars=["LGA"],
    var_name="Quarter_Metric",
    value_name="Value"
)

print(affordable_melted)
print(affordable_melted.shape)

affordable_melted[["Quarter", "Metric"]] = (
    affordable_melted["Quarter_Metric"]
    .str.rsplit("_", n=1, expand=True)
)
print(affordable_melted[["LGA", "Quarter", "Metric", "Value"]].head(10))

affordable_long = affordable_melted.pivot(
    index=["LGA", "Quarter"],
    columns="Metric",
    values="Value"
).reset_index()

affordable_long.columns.name = None
print(affordable_long)

affordable_long = affordable_long.rename(
    columns={"Affordable": "Affordable_Count","Percent":"Affordable_Percent"}
)

affordable_long["Bedroom_Group"] = "All properties"

print(affordable_long.shape)
print(affordable_long.columns.tolist())
print(affordable_long.head(10))

print(affordable_long.dtypes)

affordable_long["Quarter"] = pd.to_datetime(
    affordable_long["Quarter"],
    format="mixed"
)

print(affordable_long["Quarter"].head())
print(affordable_long["Quarter"].dtype)

affordable_long = affordable_long.sort_values(
    by=["LGA", "Quarter"]
).reset_index(drop=True)

print(affordable_long.head(10))
print((affordable_long["Affordable_Count"] == "-").sum())
print((affordable_long["Affordable_Percent"] == "-").sum())

affordable_long["Affordable_Count"] = pd.to_numeric(
    affordable_long["Affordable_Count"],
    errors="coerce"
)

affordable_long["Affordable_Percent"] = pd.to_numeric(
    affordable_long["Affordable_Percent"],
    errors="coerce"
)
print(affordable_long.dtypes)

duplicates = affordable_long.duplicated(
    subset=["LGA", "Quarter", "Bedroom_Group"]
).sum()

print("Duplicate grain rows:", duplicates)

affordable_long["Year"] = affordable_long["Quarter"].dt.year
affordable_long["Quarter_Number"] = affordable_long["Quarter"].dt.quarter

print(affordable_long[["Quarter", "Year", "Quarter_Number"]].head())

affordable_long = affordable_long[
    [
        "LGA",
        "Quarter",
        "Year",
        "Quarter_Number",
        "Bedroom_Group",
        "Affordable_Count",
        "Affordable_Percent"
    ]
]

print(affordable_long.head())
print(affordable_long.shape)

def clean_affordability_sheet(file_path, sheet_name, valid_lgas):
    df_raw = pd.read_excel(
            file_path,
            sheet_name=sheet_name,
            header=None
        )
    
    new_columns = ["LGA"]

    for col in range(1, df_raw.shape[1]):
        quarter = df_raw.iloc[1, col]
        metric = df_raw.iloc[2, col]

        new_columns.append(f"{quarter}_{metric}")

    df = df_raw.iloc[3:].copy()
    df.columns = new_columns
    df = df.reset_index(drop=True)

    df = df[df["LGA"].isin(valid_lgas)].copy()

    df = df.melt(
    id_vars=["LGA"],
    var_name="Quarter_Metric",
    value_name="Value"
    )

    df[["Quarter", "Metric"]] = (
    df["Quarter_Metric"]
    .str.rsplit("_", n=1, expand=True)
    )

    df = df.pivot(
    index=["LGA", "Quarter"],
    columns="Metric",
    values="Value"
    ).reset_index()

    df.columns.name = None

    df = df.rename(
    columns={"Affordable": "Affordable_Count","Percent":"Affordable_Percent"}
    )

    df["Bedroom_Group"] = sheet_name

    df["Quarter"] = pd.to_datetime(
    df["Quarter"],
    format="mixed"
    )

    df["Affordable_Count"] = pd.to_numeric(
    df["Affordable_Count"],
    errors="coerce"
    )

    df["Affordable_Percent"] = pd.to_numeric(
    df["Affordable_Percent"],
    errors="coerce"
    )

    df["Year"] = df["Quarter"].dt.year
    df["Quarter_Number"] = df["Quarter"].dt.quarter

    df = df.sort_values(
            ["LGA", "Quarter"]
        ).reset_index(drop=True)

    df = df[
            [
                "LGA",
                "Quarter",
                "Year",
                "Quarter_Number",
                "Bedroom_Group",
                "Affordable_Count",
                "Affordable_Percent"
            ]
        ]
    
    return df

test_all_properties = clean_affordability_sheet(affordable_file,"All properties",valid_lgas)

print(test_all_properties.shape)

print(
    "Unique LGAs:",
    test_all_properties["LGA"].nunique()
)

print(
    "Unique quarters:",
    test_all_properties["Quarter"].nunique()
)

print(
    "Earliest quarter:",
    test_all_properties["Quarter"].min()
)

print(
    "Latest quarter:",
    test_all_properties["Quarter"].max()
)

print(test_all_properties.isna().sum())

duplicates = test_all_properties.duplicated(
    subset=[
        "LGA",
        "Quarter",
        "Bedroom_Group"
    ]
).sum()

print("Duplicate grain rows:", duplicates)

print(test_all_properties.head(5))

all_affordability_data = []

for sheet in excel_file.sheet_names:

    cleaned_sheet = clean_affordability_sheet(
        affordable_file,
        sheet,
        valid_lgas
    )

    all_affordability_data.append(cleaned_sheet)

affordability_all = pd.concat(
    all_affordability_data,
    ignore_index=True
)

print(affordability_all.shape)

print(affordability_all.shape)

print(
    "Unique LGAs:",
    affordability_all["LGA"].nunique()
)

print(
    "Unique quarters:",
    affordability_all["Quarter"].nunique()
)

print(
    "Bedroom groups:",
    affordability_all["Bedroom_Group"].unique()
)

duplicates = affordability_all.duplicated(
    subset=[
        "LGA",
        "Quarter",
        "Bedroom_Group"
    ]
).sum()

print("Duplicate grain rows:", duplicates)

missing_by_group = (
    affordability_all
    .groupby("Bedroom_Group")
    [["Affordable_Count", "Affordable_Percent"]]
    .apply(lambda x: x.isna().sum())
)

print(missing_by_group)

print(
    affordability_all
    .groupby("Bedroom_Group")
    .size()
)

print(
    affordability_all["Affordable_Percent"].min()
)

print(
    affordability_all["Affordable_Percent"].max()
)

invalid_percent = affordability_all[
    (affordability_all["Affordable_Percent"] < 0)
    | (affordability_all["Affordable_Percent"] > 1)
]

print("Invalid percentage rows:", len(invalid_percent))

negative_counts = affordability_all[
    affordability_all["Affordable_Count"] < 0
]

print(
    "Negative affordable counts:",
    len(negative_counts)
)

affordability_all.to_csv(
    PROCESSED_DIR / "rental_affordability_clean.csv",
    index=False
)