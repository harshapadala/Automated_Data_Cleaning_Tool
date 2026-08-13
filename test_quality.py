import pandas as pd
import json

from src.quality import DataQualityAnalyzer


# Load datasets
before = pd.read_csv(
    "data/customer_data_dirty.csv"
)

after = pd.read_csv(
    "data/customer_data_clean.csv"
)


# Create analyzer
analyzer = DataQualityAnalyzer(
    before,
    after
)


# Generate report
report = analyzer.compare()


print()
print("=" * 55)
print("             DATA QUALITY REPORT")
print("=" * 55)

print()

print("BEFORE CLEANING")
print("-" * 30)

print(
    "Rows:",
    report["before"]["rows"]
)

print(
    "Columns:",
    report["before"]["columns"]
)

print(
    "Missing values:",
    report["before"]["missing_values"]
)

print(
    "Duplicates:",
    report["before"]["duplicates"]
)

print(
    "Quality Score:",
    report["before"]["quality_score"],
    "/ 100"
)

print()

print("AFTER CLEANING")
print("-" * 30)

print(
    "Rows:",
    report["after"]["rows"]
)

print(
    "Columns:",
    report["after"]["columns"]
)

print(
    "Missing values:",
    report["after"]["missing_values"]
)

print(
    "Duplicates:",
    report["after"]["duplicates"]
)

print(
    "Quality Score:",
    report["after"]["quality_score"],
    "/ 100"
)

print()

print("IMPROVEMENT")
print("-" * 30)

print(
    "Quality improvement:",
    report["improvement"],
    "points"
)

print()

print("=" * 55)


# Save JSON report
with open(
    "reports/cleaning_report.json",
    "w"
) as file:

    json.dump(
        report,
        file,
        indent=4
    )


print()
print("Report saved to:")
print("reports/cleaning_report.json")