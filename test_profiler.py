import pandas as pd

from src.profiler import DataProfiler


# Load dataset
df = pd.read_csv(
    "data/customer_data_dirty.csv"
)


# Create profiler
profiler = DataProfiler(df)


# Generate profile
report = profiler.profile()


print("\n")
print("=" * 50)
print("        DATASET PROFILE")
print("=" * 50)


# Basic information
print("\nBASIC INFORMATION")
print("-" * 30)

for key, value in report[
    "basic_information"
].items():

    print(f"{key}: {value}")


# Column types
print("\nCOLUMN TYPES")
print("-" * 30)

print(
    "Numeric:",
    report["column_types"]["numeric"]
)

print(
    "Text:",
    report["column_types"]["text"]
)


# Missing values
print("\nMISSING VALUES")
print("-" * 30)

if report["missing_values"]:

    for column, information in report[
        "missing_values"
    ].items():

        print(
            f"{column}: "
            f"{information['count']} "
            f"({information['percentage']}%)"
        )

else:

    print("No missing values")


# Duplicates
print("\nDUPLICATE ROWS")
print("-" * 30)

print(
    report["duplicate_rows"]
)


# Unique values
print("\nUNIQUE VALUES")
print("-" * 30)

for column, count in report[
    "unique_values"
].items():

    print(
        f"{column}: {count}"
    )


# Possible dates
print("\nPOSSIBLE DATE COLUMNS")
print("-" * 30)

print(
    report["possible_date_columns"]
)


print("\n")
print("=" * 50)
print("             END REPORT")
print("=" * 50)