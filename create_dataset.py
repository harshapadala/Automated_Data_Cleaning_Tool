import pandas as pd
import numpy as np
import random


random.seed(10)
np.random.seed(10)


names = [
    "Rahul",
    "Priya",
    "Arjun",
    "Sneha",
    "Vijay",
    "Anjali",
    "Kiran",
    "Ravi",
    "Neha",
    "Suresh"
]

cities = [
    "Hyderabad",
    "hyderabad",
    "HYDERABAD",
    "Bangalore",
    "bangalore",
    "Chennai",
    "Mumbai"
]

products = [
    "Laptop",
    "Mobile",
    "Headphones",
    "Keyboard",
    "Monitor"
]


records = []


for customer_id in range(1, 501):

    customer_name = random.choice(names)
    age = random.randint(18, 60)
    salary = random.randint(20000, 120000)
    city = random.choice(cities)
    product = random.choice(products)
    quantity = random.randint(1, 5)
    price = random.randint(500, 100000)

    email = (
        customer_name.lower()
        + str(customer_id)
        + "@gmail.com"
    )

    purchase_date = (
        f"{random.randint(1, 28):02d}/"
        f"{random.randint(1, 12):02d}/2025"
    )

    records.append([
        customer_id,
        customer_name,
        age,
        salary,
        city,
        product,
        quantity,
        price,
        email,
        purchase_date
    ])


columns = [
    "customer_id",
    "name",
    "age",
    "salary",
    "city",
    "product",
    "quantity",
    "price",
    "email",
    "purchase_date"
]


df = pd.DataFrame(
    records,
    columns=columns
)


# Add missing values
for _ in range(25):

    row = random.randint(0, len(df) - 1)

    column = random.choice([
        "name",
        "age",
        "salary",
        "city",
        "email"
    ])

    df.loc[row, column] = np.nan


# Add invalid ages
df.loc[10, "age"] = 150
df.loc[25, "age"] = -5


# Add salary outliers
df.loc[50, "salary"] = 5000000
df.loc[100, "salary"] = 10000000


# Add invalid prices
df.loc[75, "price"] = -5000
df.loc[125, "price"] = -1000


# Add invalid emails
df.loc[40, "email"] = "rahul@gmail"
df.loc[90, "email"] = "wrong-email"


# Add unwanted spaces
df.loc[15, "name"] = "  Rahul  "
df.loc[30, "city"] = " Hyderabad "


# Add duplicate records
duplicate_rows = df.iloc[20:30].copy()

df = pd.concat(
    [df, duplicate_rows],
    ignore_index=True
)


# Save the dataset
file_path = "data/customer_data_dirty.csv"

df.to_csv(
    file_path,
    index=False
)


print("Dataset created successfully.")
print()
print("Rows:", len(df))
print("Columns:", len(df.columns))
print()
print("File:", file_path)
