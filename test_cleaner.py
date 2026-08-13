import pandas as pd

from src.cleaner import DataCleaner


# Load dirty dataset
df = pd.read_csv(
    "data/customer_data_dirty.csv"
)


print("BEFORE CLEANING")
print("-------------------------")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print(
    "Missing values:",
    df.isna().sum().sum()
)
print(
    "Duplicate rows:",
    df.duplicated().sum()
)


# Create cleaning engine
cleaner = DataCleaner(df)


# Run cleaning
cleaned_data = cleaner.clean(use_ml=True)



print("\nAFTER CLEANING")
print("-------------------------")
print(
    "Rows:",
    len(cleaned_data)
)

print(
    "Columns:",
    len(cleaned_data.columns)
)

print(
    "Missing values:",
    cleaned_data.isna().sum().sum()
)

print(
    "Duplicate rows:",
    cleaned_data.duplicated().sum()
)


# Print cleaning log
print("\nCLEANING LOG")
print("-------------------------")

for item in cleaner.get_log():

    print(item)


# Save cleaned dataset
cleaned_data.to_csv(
    "data/customer_data_clean.csv",
    index=False
)


print("\nCleaned dataset saved successfully.")