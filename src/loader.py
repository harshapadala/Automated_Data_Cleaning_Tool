import os
import pandas as pd


class DataLoader:

    def load(self, file_path):

        if not os.path.exists(file_path):

            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        extension = os.path.splitext(
            file_path
        )[1].lower()

        if extension == ".csv":

            data = pd.read_csv(
                file_path
            )

        elif extension in [".xlsx", ".xls"]:

            data = pd.read_excel(
                file_path
            )

        else:

            raise ValueError(
                "Unsupported file format. "
                "Use CSV or Excel."
            )

        if data.empty:

            raise ValueError(
                "The uploaded dataset is empty."
            )

        return data