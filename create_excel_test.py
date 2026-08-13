import pandas as pd

csv_file = "data/customer_data_dirty.csv"
excel_file = "data/customer_data_dirty.xlsx"

data = pd.read_csv(csv_file)

data.to_excel(
    excel_file,
    index=False
)

print("Excel test file created successfully.")
print("File:", excel_file)