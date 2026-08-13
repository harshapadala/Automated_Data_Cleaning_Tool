import pandas as pd

from src.cleaner import DataCleaner
from src.quality import DataQualityAnalyzer
from src.report import ReportGenerator


# -----------------------------------------
# Load original dataset
# -----------------------------------------

before = pd.read_csv(
    "data/customer_data_dirty.csv"
)


# -----------------------------------------
# Clean dataset
# -----------------------------------------

cleaner = DataCleaner(before)

after = cleaner.clean(
    use_ml=True
)


# -----------------------------------------
# Save cleaned dataset
# -----------------------------------------

after.to_csv(
    "data/customer_data_clean.csv",
    index=False
)


# -----------------------------------------
# Analyze quality
# -----------------------------------------

analyzer = DataQualityAnalyzer(
    before,
    after,
    cleaner.get_log()
)

quality_report = analyzer.compare()


# -----------------------------------------
# Generate report
# -----------------------------------------

generator = ReportGenerator(
    quality_report,
    cleaner.get_log()
)


generator.save_html(
    "reports/cleaning_report.html"
)


print()
print("=" * 55)
print("REPORT GENERATED SUCCESSFULLY")
print("=" * 55)

print()

print(
    "Before Quality Score:",
    quality_report["before"]["quality_score"]
)

print(
    "After Quality Score:",
    quality_report["after"]["quality_score"]
)

print(
    "Improvement:",
    quality_report["improvement"]
)

print()

print(
    "Clean dataset:"
)

print(
    "data/customer_data_clean.csv"
)

print()

print(
    "HTML report:"
)

print(
    "reports/cleaning_report.html"
)

print()

print("=" * 55)