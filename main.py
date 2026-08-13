import os
import sys
import pandas as pd

from src.profiler import DataProfiler
from src.cleaner import DataCleaner
from src.quality import DataQualityAnalyzer
from src.report import ReportGenerator
from src.loader import DataLoader


# -----------------------------------------
# Configuration
# -----------------------------------------
if len(sys.argv) > 1:
    INPUT_FILE = sys.argv[1]
else:
    INPUT_FILE = "data/customer_data_dirty.csv"


CLEAN_FILE = "data/customer_data_clean.csv"

REPORT_FILE = "reports/cleaning_report.html"


# -----------------------------------------
# Create required folders
# -----------------------------------------

os.makedirs("data", exist_ok=True)

os.makedirs("reports", exist_ok=True)


# -----------------------------------------
# Load dataset
# -----------------------------------------

print()
print("=" * 60)
print("        AUTOMATED DATA CLEANING TOOL")
print("=" * 60)

print()

print("Loading dataset...")


loader = DataLoader()

data = loader.load(
    INPUT_FILE
)

print(
    f"Dataset loaded: {len(data)} rows, "
    f"{len(data.columns)} columns"
)


# -----------------------------------------
# Profile dataset
# -----------------------------------------

print()
print("Running data profiler...")

profiler = DataProfiler(data)

profile = profiler.profile()

print("Profiling completed.")

print(
    "Missing values:",
    data.isna().sum().sum()
)

print(
    "Duplicate rows:",
    data.duplicated().sum()
)


# -----------------------------------------
# Clean dataset
# -----------------------------------------

print()
print("Running cleaning engine...")

cleaner = DataCleaner(data)

cleaned_data = cleaner.clean(
    use_ml=True
)

print("Cleaning completed.")


# -----------------------------------------
# Save cleaned dataset
# -----------------------------------------

cleaned_data.to_csv(
    CLEAN_FILE,
    index=False
)

print()
print(
    "Clean dataset saved:",
    CLEAN_FILE
)


# -----------------------------------------
# Calculate quality
# -----------------------------------------

print()
print("Calculating data quality...")

quality_analyzer = DataQualityAnalyzer(
    data,
    cleaned_data,
    cleaner.get_log()
)

quality_report = (
    quality_analyzer.compare()
)

print(
    "Before quality:",
    quality_report["before"]["quality_score"]
)

print(
    "After quality:",
    quality_report["after"]["quality_score"]
)

print(
    "Improvement:",
    quality_report["improvement"]
)


# -----------------------------------------
# Generate report
# -----------------------------------------

print()
print("Generating report...")

report_generator = ReportGenerator(
    quality_report,
    cleaner.get_log()
)

report_generator.save_html(
    REPORT_FILE
)

print(
    "Report saved:",
    REPORT_FILE
)


# -----------------------------------------
# Final summary
# -----------------------------------------

print()
print("=" * 60)
print("             PROCESS COMPLETED")
print("=" * 60)

print()

print(
    "Original rows:",
    len(data)
)

print(
    "Clean rows:",
    len(cleaned_data)
)

print(
    "Original columns:",
    len(data.columns)
)

print(
    "Clean columns:",
    len(cleaned_data.columns)
)

print(
    "Missing values:",
    cleaned_data.isna().sum().sum()
)

print(
    "Duplicates:",
    cleaned_data.duplicated().sum()
)

print()

print(
    "Cleaned file:",
    CLEAN_FILE
)

print(
    "HTML report:",
    REPORT_FILE
)

print()

print("=" * 60)