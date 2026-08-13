import pandas as pd
import numpy as np


class DataProfiler:

    def __init__(self, data):
        self.data = data.copy()

    def basic_information(self):

        rows, columns = self.data.shape

        memory = (
            self.data.memory_usage(deep=True).sum()
            / 1024
        )

        return {
            "rows": rows,
            "columns": columns,
            "memory_usage_kb": round(memory, 2)
        }

    def column_types(self):

        numeric_columns = self.data.select_dtypes(
            include=np.number
        ).columns.tolist()

        text_columns = self.data.select_dtypes(
            include=["object", "string"]
        ).columns.tolist()

        return {
            "numeric": numeric_columns,
            "text": text_columns
        }

    def missing_values(self):

        missing = self.data.isna().sum()

        missing = missing[
            missing > 0
        ].sort_values(ascending=False)

        result = {}

        for column, count in missing.items():

            percentage = (
                count / len(self.data)
            ) * 100

            result[column] = {
                "count": int(count),
                "percentage": round(
                    percentage,
                    2
                )
            }

        return result

    def duplicate_rows(self):

        return int(
            self.data.duplicated().sum()
        )

    def numerical_summary(self):

        numeric_data = self.data.select_dtypes(
            include=np.number
        )

        if numeric_data.empty:
            return {}

        result = {}

        for column in numeric_data.columns:

            result[column] = {
                "minimum": numeric_data[column].min(),
                "maximum": numeric_data[column].max(),
                "mean": round(
                    numeric_data[column].mean(),
                    2
                ),
                "median": round(
                    numeric_data[column].median(),
                    2
                )
            }

        return result

    def unique_values(self):

        result = {}

        for column in self.data.columns:

            result[column] = int(
                self.data[column].nunique(
                    dropna=True
                )
            )

        return result

    def possible_date_columns(self):

        date_columns = []

        text_columns = self.data.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:

            converted = pd.to_datetime(
                self.data[column],
                errors="coerce",
                format="mixed"
            )

            valid_percentage = (
                converted.notna().mean()
            ) * 100

            if valid_percentage >= 80:
                date_columns.append(column)

        return date_columns

    def profile(self):

        report = {
            "basic_information":
                self.basic_information(),

            "column_types":
                self.column_types(),

            "missing_values":
                self.missing_values(),

            "duplicate_rows":
                self.duplicate_rows(),

            "numerical_summary":
                self.numerical_summary(),

            "unique_values":
                self.unique_values(),

            "possible_date_columns":
                self.possible_date_columns()
        }

        return report