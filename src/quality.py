import pandas as pd


class DataQualityAnalyzer:

    def __init__(self, before, after, cleaning_log=None):

        self.before = before.copy()
        self.after = after.copy()

        self.cleaning_log = cleaning_log or []

    # -----------------------------------------
    # Completeness
    # -----------------------------------------

    def completeness_score(self, data):

        total_cells = data.shape[0] * data.shape[1]

        if total_cells == 0:
            return 100.0

        missing_cells = data.isna().sum().sum()

        score = (
            1 - (missing_cells / total_cells)
        ) * 100

        return round(score, 2)

    # -----------------------------------------
    # Uniqueness
    # -----------------------------------------

    def uniqueness_score(self, data):

        if len(data) == 0:
            return 100.0

        duplicate_rows = data.duplicated().sum()

        score = (
            1 - (duplicate_rows / len(data))
        ) * 100

        return round(score, 2)

    # -----------------------------------------
    # Validity
    # -----------------------------------------

    def validity_score(self, data):

        problems = 0
        total_checks = 0

        # Numeric columns
        numeric_columns = data.select_dtypes(
            include="number"
        ).columns

        for column in numeric_columns:

            values = data[column]

            total_checks += len(values)

            invalid = (
                values.isna().sum()
                +
                (values == float("inf")).sum()
                +
                (values == float("-inf")).sum()
            )

            problems += invalid

        # Email validation
        if "email" in data.columns:

            emails = data["email"].dropna()

            total_checks += len(emails)

            invalid_emails = (
                ~emails.astype(str).str.match(
                    r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
                )
            ).sum()

            problems += invalid_emails

        if total_checks == 0:
            return 100.0

        score = (
            1 - (problems / total_checks)
        ) * 100

        return round(
            max(score, 0),
            2
        )

    # -----------------------------------------
    # Consistency
    # -----------------------------------------

    def consistency_score(self, data):

        text_columns = data.select_dtypes(
            include="object"
        ).columns

        if len(text_columns) == 0:
            return 100.0

        problems = 0
        checks = 0

        for column in text_columns:

            values = data[column].dropna()

            for value in values:

                text = str(value)

                checks += 1

                if text != text.strip():

                    problems += 1

                if "  " in text:

                    problems += 1

        if checks == 0:
            return 100.0

        score = (
            1 - (problems / checks)
        ) * 100

        return round(
            max(score, 0),
            2
        )

    # -----------------------------------------
    # Anomaly safety
    # -----------------------------------------

    def anomaly_score(self):

        anomaly_count = 0

        for item in self.cleaning_log:

            if item.get("operation") == "Isolation Forest":

                anomaly_count = item.get(
                    "anomalies_detected",
                    0
                )

        if len(self.after) == 0:
            return 100.0

        anomaly_ratio = (
            anomaly_count / len(self.after)
        )

        score = (
            1 - anomaly_ratio
        ) * 100

        return round(
            max(score, 0),
            2
        )

    # -----------------------------------------
    # Overall score
    # -----------------------------------------

    def calculate_score(self, data):

        completeness = self.completeness_score(
            data
        )

        uniqueness = self.uniqueness_score(
            data
        )

        validity = self.validity_score(
            data
        )

        consistency = self.consistency_score(
            data
        )

        anomaly = self.anomaly_score()

        score = (
            completeness * 0.25
            +
            validity * 0.25
            +
            uniqueness * 0.20
            +
            consistency * 0.15
            +
            anomaly * 0.15
        )

        return round(score, 2)

    # -----------------------------------------
    # Full comparison
    # -----------------------------------------

    def compare(self):

        before_completeness = (
            self.completeness_score(
                self.before
            )
        )

        after_completeness = (
            self.completeness_score(
                self.after
            )
        )

        before_uniqueness = (
            self.uniqueness_score(
                self.before
            )
        )

        after_uniqueness = (
            self.uniqueness_score(
                self.after
            )
        )

        before_validity = (
            self.validity_score(
                self.before
            )
        )

        after_validity = (
            self.validity_score(
                self.after
            )
        )

        before_consistency = (
            self.consistency_score(
                self.before
            )
        )

        after_consistency = (
            self.consistency_score(
                self.after
            )
        )

        before_score = self.calculate_score(
            self.before
        )

        after_score = self.calculate_score(
            self.after
        )

        return {

            "before": {

                "rows": len(self.before),

                "columns": len(
                    self.before.columns
                ),

                "missing_values": int(
                    self.before.isna().sum().sum()
                ),

                "duplicates": int(
                    self.before.duplicated().sum()
                ),

                "completeness": (
                    before_completeness
                ),

                "validity": (
                    before_validity
                ),

                "uniqueness": (
                    before_uniqueness
                ),

                "consistency": (
                    before_consistency
                ),

                "quality_score": (
                    before_score
                )
            },

            "after": {

                "rows": len(self.after),

                "columns": len(
                    self.after.columns
                ),

                "missing_values": int(
                    self.after.isna().sum().sum()
                ),

                "duplicates": int(
                    self.after.duplicated().sum()
                ),

                "completeness": (
                    after_completeness
                ),

                "validity": (
                    after_validity
                ),

                "uniqueness": (
                    after_uniqueness
                ),

                "consistency": (
                    after_consistency
                ),

                "quality_score": (
                    after_score
                )
            },

            "anomaly_score": (
                self.anomaly_score()
            ),

            "improvement": round(
                after_score - before_score,
                2
            )
        }