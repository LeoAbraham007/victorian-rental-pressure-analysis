import pandas as pd

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

rent_file = RAW_DIR / "Quarterly median rents by Local Government Area - June Quarter 2026.xlsx"
excel_file = pd.ExcelFile(rent_file)

##print(excel_file.sheet_names)

rent_raw = pd.read_excel(
    rent_file,
    sheet_name="All properties",
    header=None
)

##print(rent_raw.head())
##print(rent_raw.shape)
##print(rent_raw.columns.tolist())
##print(rent_raw.info())
##print(rent_raw.isna().sum())

##print(rent_raw.iloc[:10, :10])
##print(rent_raw.iloc[-10:, :5])

new_columns = ["Region", "LGA"]

for col in range(2, rent_raw.shape[1]):
    quarter = rent_raw.iloc[1, col]
    metric = rent_raw.iloc[2, col]

    new_columns.append(f"{quarter}_{metric}")

#print(new_columns[:10])
#print(len(new_columns))

rent_clean = rent_raw.iloc[3:].copy()
rent_clean.columns = new_columns
rent_clean = rent_clean.reset_index(drop=True)

#print(rent_clean.head())
#print(rent_clean.shape)

rent_clean["Region"] = rent_clean["Region"].ffill()
#print(rent_clean[["Region","LGA"]].tail(20))
#print(rent_clean[["Region", "LGA"]].to_string())

rent_lga = rent_clean[
    rent_clean["LGA"].notna()
    & (rent_clean["LGA"] != "Group Total")
    & (~rent_clean["Region"].isin(["Table Total", "METRO NON-METRO"]))
].copy()

#print(rent_lga.shape)
#print(rent_lga["LGA"].nunique())

rent_melted = rent_lga.melt(
    id_vars=["Region", "LGA"],
    var_name="Quarter_Metric",
    value_name="Value"
)

#print(rent_melted)
#print(rent_melted.shape)

rent_melted[["Quarter", "Metric"]] = (
    rent_melted["Quarter_Metric"]
    .str.rsplit("_", n=1, expand=True)
)
#print(rent_melted[["Region", "LGA", "Quarter", "Metric", "Value"]].head(10))

rent_long = rent_melted.pivot(
    index=["Region", "LGA", "Quarter"],
    columns="Metric",
    values="Value"
).reset_index()

rent_long.columns.name = None
#print(rent_long)

rent_long = rent_long.rename(
    columns={"Median": "Median_Rent"}
)

rent_long["Dwelling_Type"] = "All properties"

#print(rent_long.shape)
#print(rent_long.columns.tolist())
#print(rent_long.head(10))

#print(rent_long.dtypes)

rent_long["Quarter"] = pd.to_datetime(
    rent_long["Quarter"],
    format="%b %Y"
)

#print(rent_long["Quarter"].head())
#print(rent_long["Quarter"].dtype)

rent_long = rent_long.sort_values(
    by=["LGA", "Quarter"]
).reset_index(drop=True)

#print(rent_long[["LGA", "Quarter", "Count", "Median_Rent"]].head(10))

print((rent_long["Count"] == "-").sum())
print((rent_long["Median_Rent"] == "-").sum())

rent_long["Count"] = pd.to_numeric(
    rent_long["Count"],
    errors="coerce"
)

rent_long["Median_Rent"] = pd.to_numeric(
    rent_long["Median_Rent"],
    errors="coerce"
)
print(rent_long.dtypes)

print(rent_long.isna().sum())
print("Unique LGAs:", rent_long["LGA"].unique())
print("Unique quarters:", rent_long["Quarter"].unique())
print("Earliest:", rent_long["Quarter"].min())
print("Latest:", rent_long["Quarter"].max())
#print("Rows:", len(rent_long))

duplicates = rent_long.duplicated(
    subset=["LGA", "Quarter", "Dwelling_Type"]
).sum()

print("Duplicate grain rows:", duplicates)

melbourne_check = rent_long[
    rent_long["LGA"] == "Melbourne"
]

print(
    melbourne_check[
        ["Quarter", "Count", "Median_Rent"]
    ].tail(10)
)

rent_long["Year"] = rent_long["Quarter"].dt.year
rent_long["Quarter_Number"] = rent_long["Quarter"].dt.quarter

#print(rent_long[["Quarter", "Year", "Quarter_Number"]].head())

rent_long = rent_long[
    [
        "Region",
        "LGA",
        "Quarter",
        "Year",
        "Quarter_Number",
        "Dwelling_Type",
        "Count",
        "Median_Rent"
    ]
]

#print(rent_long.head())
#print(rent_long.shape)

output_file = PROCESSED_DIR / "rent_all_properties_clean.csv"
rent_long.to_csv(
    output_file,
    index=False
)

def clean_rent_sheet(file_path, sheet_name):

    df_raw = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        header=None
    )
    new_columns = ["Region", "LGA"]

    for col in range(2, df_raw.shape[1]):
        quarter = df_raw.iloc[1, col]
        metric = df_raw.iloc[2, col]

        new_columns.append(f"{quarter}_{metric}")

    df = df_raw.iloc[3:].copy()

    df.columns = new_columns

    df = df.reset_index(drop=True)

    df["Region"] = df["Region"].ffill()

    df = df[
        df["LGA"].notna()
        & (df["LGA"] != "Group Total")
        & (~df["Region"].isin(["Table Total", "METRO NON-METRO"]))
    ].copy()

    df = df.melt(
        id_vars=["Region", "LGA"],
        var_name="Quarter_Metric",
        value_name="Value"
    )

    df[["Quarter", "Metric"]] = (
        df["Quarter_Metric"]
        .str.rsplit("_", n=1, expand=True)
    )

    df = df.pivot(
        index=["Region", "LGA", "Quarter"],
        columns="Metric",
        values="Value"
    ).reset_index()

    df.columns.name = None

    df = df.rename(
        columns={"Median": "Median_Rent"}
    )

    df["Dwelling_Type"] = sheet_name

    df["Quarter"] = pd.to_datetime(
        df["Quarter"],
        format="%b %Y"
    )

    df["Count"] = pd.to_numeric(
        df["Count"],
        errors="coerce"
    )

    df["Median_Rent"] = pd.to_numeric(
        df["Median_Rent"],
        errors="coerce"
    )

    df["Year"] = df["Quarter"].dt.year
    df["Quarter_Number"] = df["Quarter"].dt.quarter

    df = df.sort_values(
        ["LGA", "Quarter"]
    ).reset_index(drop=True)

    df = df[
        [
            "Region",
            "LGA",
            "Quarter",
            "Year",
            "Quarter_Number",
            "Dwelling_Type",
            "Count",
            "Median_Rent"
        ]
    ]

    return df
    

test_flat = clean_rent_sheet(
    rent_file,
    "1 bedroom flat"
)

all_rent_data = []

for sheet in excel_file.sheet_names:

    cleaned_sheet = clean_rent_sheet(
        rent_file,
        sheet
    )

    all_rent_data.append(cleaned_sheet)

rent_all = pd.concat(
    all_rent_data,
    ignore_index=True
)

print(rent_all.shape)

print(
    "Unique LGAs:",
    rent_all["LGA"].nunique()
)

print(
    "Unique quarters:",
    rent_all["Quarter"].nunique()
)

print(
    "Dwelling types:",
    rent_all["Dwelling_Type"].unique()
)

duplicates = rent_all.duplicated(
    subset=[
        "LGA",
        "Quarter",
        "Dwelling_Type"
    ]
).sum()

print("Duplicate grain rows:", duplicates)

missing_by_type = (
    rent_all
    .groupby("Dwelling_Type")
    [["Count", "Median_Rent"]]
    .apply(lambda x: x.isna().sum())
)

print(missing_by_type)
print(rent_all.head(5))

rent_all.to_csv(
    PROCESSED_DIR / "rental_market_clean.csv",
    index=False
)