import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

class DataCleaner:
    def __init__(self, data):
        self.data = data.copy()
        self.log = []
    def remove_duplicates(self):

        before = len(self.data)

        self.data = (
            self.data
            .drop_duplicates()
            .reset_index(drop=True)
        )
        removed = before - len(self.data)

        self.log.append({
            "operation": "Duplicate removal",
            "affected_rows": removed
        })

        return self

    # -----------------------------------------
    # Clean text columns
    # -----------------------------------------

    def clean_text(self):

        text_columns = self.data.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:

            self.data[column] = (
                self.data[column]
                .astype("string")
                .str.strip()
                .str.replace(
                    r"\s+",
                    " ",
                    regex=True
                )
            )

        self.log.append({
            "operation": "Text cleaning",
            "columns": list(text_columns)
        })

        return self

    # -----------------------------------------
    # Handle missing values
    # -----------------------------------------

    def fill_missing_values(self):

        numeric_columns = self.data.select_dtypes(
            include=np.number
        ).columns

        text_columns = self.data.select_dtypes(
            include=["object", "string"]
        ).columns

        numeric_filled = 0
        text_filled = 0

        # Numeric columns
        for column in numeric_columns:

            missing = self.data[column].isna().sum()

            if missing > 0:

                median_value = (
                    self.data[column].median()
                )

                self.data[column] = (
                    self.data[column]
                    .fillna(median_value)
                )

                numeric_filled += missing

        # Text columns
        for column in text_columns:

            missing = self.data[column].isna().sum()

            if missing > 0:

                mode_values = (
                    self.data[column].mode()
                )

                if not mode_values.empty:

                    replacement = mode_values.iloc[0]

                    self.data[column] = (
                        self.data[column]
                        .fillna(replacement)
                    )

                    text_filled += missing

        self.log.append({
            "operation": "Missing value treatment",
            "numeric_values_filled": int(numeric_filled),
            "text_values_filled": int(text_filled)
        })

        return self

    # -----------------------------------------
    # Fix obviously invalid numeric values
    # -----------------------------------------

    def fix_invalid_values(self):

        changes = 0

        # Age
        if "age" in self.data.columns:

            invalid_age = (
                (self.data["age"] < 0) |
                (self.data["age"] > 120)
            )

            count = invalid_age.sum()

            if count > 0:

                median_age = self.data.loc[
                    ~invalid_age,
                    "age"
                ].median()

                self.data.loc[
                    invalid_age,
                    "age"
                ] = median_age

                changes += count

        # Quantity
        if "quantity" in self.data.columns:

            invalid_quantity = (
                self.data["quantity"] <= 0
            )

            count = invalid_quantity.sum()

            if count > 0:

                self.data.loc[
                    invalid_quantity,
                    "quantity"
                ] = 1

                changes += count

        # Price
        if "price" in self.data.columns:

            invalid_price = (
                self.data["price"] < 0
            )

            count = invalid_price.sum()

            if count > 0:

                median_price = self.data.loc[
                    ~invalid_price,
                    "price"
                ].median()

                self.data.loc[
                    invalid_price,
                    "price"
                ] = median_price

                changes += count

        self.log.append({
            "operation": "Invalid value correction",
            "values_corrected": int(changes)
        })

        return self

    # -----------------------------------------
    # Detect and remove outliers
    # -----------------------------------------

    def remove_outliers(self, threshold=3):

        numeric_columns = self.data.select_dtypes(
            include=np.number
        ).columns

        rows_to_remove = set()

        for column in numeric_columns:

            # Skip ID columns
            if column.endswith("_id"):
                continue

            values = self.data[column]

            if values.nunique() < 5:
                continue

            mean = values.mean()
            std = values.std()

            if std == 0 or pd.isna(std):
                continue

            z_scores = (
                (values - mean) / std
            ).abs()

            outlier_indexes = self.data.index[
                z_scores > threshold
            ]

            rows_to_remove.update(
                outlier_indexes
            )

        before = len(self.data)

        if rows_to_remove:

            self.data = self.data.drop(
                index=list(rows_to_remove)
            )

        self.data.reset_index(
            drop=True,
            inplace=True
        )

        removed = before - len(self.data)

        self.log.append({
            "operation": "Outlier removal",
            "affected_rows": int(removed),
            "method": "Z-score",
            "threshold": threshold
        })

        return self

    # -----------------------------------------
    # Detect date columns
    # -----------------------------------------

    def process_dates(self):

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

            valid_ratio = (
                converted.notna().mean()
            )

            if valid_ratio >= 0.80:

                self.data[column] = converted

                date_columns.append(column)

        for column in date_columns:

            self.data[f"{column}_year"] = (
                self.data[column].dt.year
            )

            self.data[f"{column}_month"] = (
                self.data[column].dt.month
            )

            self.data[f"{column}_day"] = (
                self.data[column].dt.day
            )

            self.data.drop(
                columns=[column],
                inplace=True
            )

        self.log.append({
            "operation": "Date processing",
            "columns": date_columns
        })

        return self
    def validate_emails(self):
        if "email" not in self.data.columns:
            return self

        pattern = (
            r"^[A-Za-z0-9._%+-]+"
            r"@[A-Za-z0-9.-]+\."
            r"[A-Za-z]{2,}$"
        )

        valid_email = self.data["email"].astype("string").str.match(
            pattern,
            na=False
        )

        invalid_count = int((~valid_email).sum())

        if invalid_count > 0:
            self.data.loc[~valid_email, "email"] = pd.NA

        self.log.append({
            "operation": "Email validation",
            "invalid_emails": invalid_count
        })

        return self

    def standardize_categories(self):
        text_columns = self.data.select_dtypes(
            include=["object", "string"]
        ).columns

        changed_columns = []

        for column in text_columns:
            if column == "email":
                continue

            original = self.data[column].copy()

            self.data[column] = (
                self.data[column]
                .astype("string")
                .str.strip()
                .str.lower()
            )

            if not self.data[column].equals(original):
                changed_columns.append(column)

        self.log.append({
            "operation": "Category standardization",
            "columns": changed_columns
        })

        return self

    def detect_iqr_outliers(self):
        numeric_columns = self.data.select_dtypes(
            include=np.number
        ).columns

        outlier_report = {}

        for column in numeric_columns:

            if column.endswith("_id"):
                continue

            values = self.data[column].dropna()

            if values.nunique() < 5:
                continue

            q1 = values.quantile(0.25)
            q3 = values.quantile(0.75)

            iqr = q3 - q1

            lower_limit = q1 - 1.5 * iqr
            upper_limit = q3 + 1.5 * iqr

            mask = (
                (self.data[column] < lower_limit) |
                (self.data[column] > upper_limit)
            )

            count = int(mask.sum())

            if count > 0:

                outlier_report[column] = {
                    "count": count,
                    "lower_limit": round(
                        lower_limit, 2
                    ),
                    "upper_limit": round(
                        upper_limit, 2
                    )
                }

        self.log.append({
            "operation": "IQR outlier detection",
            "columns": outlier_report
        })

        return self
    def detect_ml_anomalies(self, contamination=0.02):
        numeric_columns = self.data.select_dtypes(
            include=np.number
        ).columns.tolist()

        numeric_columns = [
            column
            for column in numeric_columns
            if not column.endswith("_id")
        ]

        if len(numeric_columns) < 2:
            return self

        model = IsolationForest(
            contamination=contamination,
            random_state=42
        )

        data_for_model = self.data[numeric_columns].dropna()

        if data_for_model.empty:
            self.data["anomaly_flag"] = False
            self.log.append({
                "operation": "Isolation Forest",
                "anomalies_detected": 0
            })
            return self

        predictions = model.fit_predict(data_for_model)

        self.data["anomaly_flag"] = False
        anomaly_indices = data_for_model.index[predictions == -1]
        self.data.loc[anomaly_indices, "anomaly_flag"] = True

        anomaly_count = int(self.data["anomaly_flag"].sum())

        self.log.append({
            "operation": "Isolation Forest",
            "anomalies_detected": anomaly_count
        })

        return self

    # -----------------------------------------
    # Complete cleaning pipeline
    # -----------------------------------------

    def clean(self, use_ml=False):
        self.remove_duplicates()
        self.clean_text()
        self.standardize_categories()
        self.validate_emails()
        self.fill_missing_values()
        self.fix_invalid_values()
        self.detect_iqr_outliers()
        self.remove_outliers()
        self.process_dates()

        if use_ml:
            self.detect_ml_anomalies()

        return self.data

    # -----------------------------------------
    # Return cleaning log
    # -----------------------------------------

    def get_log(self):
        return self.log