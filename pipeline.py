
import pandas as pd
import numpy as np
import os

# ==========================================
# 1. LOAD RAW DATA
# ==========================================

df = pd.read_csv("data/raw/orders_raw.csv")

original_rows = len(df)
original_columns = len(df.columns)

print("\n========== ORIGINAL DATASET ==========")
print("Original Shape:", df.shape)
print(df.head())


# ==========================================
# 2. REMOVE DUPLICATES
# ==========================================

duplicate_count = int(df.duplicated().sum())

df = df.drop_duplicates().copy()

print("\nDuplicates Removed:", duplicate_count)


# ==========================================
# 3. CLEAN CUSTOMER ID
# ==========================================

df["customer_id"] = (
    df["customer_id"]
    .fillna("Unknown")
    .astype("string")
    .str.strip()
)


# ==========================================
# 4. CLEAN UNIT PRICE
# ==========================================

df["unit_price"] = (
    df["unit_price"]
    .astype("string")
    .str.replace("Rs", "", case=False, regex=False)
    .str.replace("PKR", "", case=False, regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="coerce"
)


# ==========================================
# 5. CLEAN ORDER DATE
# ==========================================

df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)


# ==========================================
# 6. CLEAN QUANTITY
# ==========================================

df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
).astype("float64")

df.loc[df["quantity"] <= 0, "quantity"] = np.nan


# ==========================================
# 7. CLEAN DELIVERY DAYS
# ==========================================

df["delivery_days"] = pd.to_numeric(
    df["delivery_days"],
    errors="coerce"
).astype("float64")

df.loc[df["delivery_days"] <= 0, "delivery_days"] = np.nan


# ==========================================
# 8. CLEAN RATINGS
# ==========================================

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
).astype("float64")

df.loc[
    (df["rating"] < 1) | (df["rating"] > 5),
    "rating"
] = np.nan


# ==========================================
# 9. CLEAN TEXT COLUMNS
# ==========================================

text_columns = ["city", "category", "payment"]

for column in text_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )


# ==========================================
# 10. STANDARDIZE CITY NAMES
# ==========================================

city_mapping = {
    "Isb": "Islamabad",
    "Khi": "Karachi",
    "Lhr": "Lahore"
}

df["city"] = df["city"].replace(city_mapping)


# ==========================================
# 11. STANDARDIZE CATEGORY NAMES
# ==========================================

df["category"] = df["category"].replace({
    "Fashion": "Fashion",
    "Beauty": "Beauty",
    "Books": "Books",
    "Electronics": "Electronics",
    "Groceries": "Groceries",
    "Home & Kitchen": "Home & Kitchen"
})


# ==========================================
# 12. CREATE OUTPUT FOLDERS
# ==========================================

os.makedirs("data/clean", exist_ok=True)
os.makedirs("outputs", exist_ok=True)


# ==========================================
# 13. SAVE CLEANED DATA
# ==========================================

df.to_csv(
    "data/clean/orders_clean.csv",
    index=False
)


# ==========================================
# 14. GENERATE DATA QUALITY REPORT
# ==========================================

missing_values = df.isnull().sum()

report = f"""
========================================
SHOPLANE DATA QUALITY REPORT
========================================

Original Rows: {original_rows}
Original Columns: {original_columns}

Duplicates Removed: {duplicate_count}

Final Rows: {len(df)}
Final Columns: {len(df.columns)}

----------------------------------------
MISSING VALUES
----------------------------------------

{missing_values.to_string()}

Total Missing Values: {int(missing_values.sum())}

----------------------------------------
DATA TYPES
----------------------------------------

{df.dtypes.to_string()}

----------------------------------------
STANDARDIZED CITY NAMES
----------------------------------------

{df["city"].value_counts().to_string()}

----------------------------------------
STANDARDIZED CATEGORIES
----------------------------------------

{df["category"].value_counts().to_string()}

----------------------------------------
PAYMENT METHODS
----------------------------------------

{df["payment"].value_counts().to_string()}

========================================
END OF REPORT
========================================
"""

with open(
    "outputs/data_quality_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)


# ==========================================
# 15. FINAL RESULTS
# ==========================================

print("\n========== CLEANING COMPLETED ==========")

print("Original Shape:", (original_rows, original_columns))
print("Duplicates Removed:", duplicate_count)
print("Final Shape:", df.shape)

print("\nRemaining Missing Values:")
print(missing_values)

print("\nStandardized Cities:")
print(df["city"].value_counts())

print("\nStandardized Categories:")
print(df["category"].value_counts())

print("\nCleaned Dataset Saved:")
print("data/clean/orders_clean.csv")

print("\nQuality Report Saved:")
print("outputs/data_quality_report.txt")

print("\n========== PIPELINE FINISHED ==========")
