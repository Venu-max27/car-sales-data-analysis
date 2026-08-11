import mysql.connector
import random
from datetime import date, timedelta

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="database123",
    database="car_sales_project"
)

cursor = connection.cursor()

car_models = [
    "Swift", "Creta", "Nexon", "City", "Fortuner",
    "Venue", "Baleno", "Seltos", "Thar", "Verna"
]

brands = [
    "Maruti", "Hyundai", "Tata", "Honda", "Toyota",
    "Kia", "Mahindra"
]

regions = [
    "North", "South", "East", "West", "Central"
]

start_date = date(2021, 1, 1)
end_date = date(2025, 12, 31)

data = []

for i in range(5000):

    random_days = random.randint(
        0,
        (end_date - start_date).days
    )

    sale_date = start_date + timedelta(days=random_days)

    car_model = random.choice(car_models)
    brand = random.choice(brands)
    region = random.choice(regions)

    units_sold = random.randint(1, 20)

    price = random.randint(500000, 5000000)

    cost_price = price * random.uniform(0.70, 0.90)

    total_amount = units_sold * price

    total_cost = units_sold * cost_price

    profit_loss = total_amount - total_cost

    data.append((
        sale_date,
        car_model,
        brand,
        region,
        units_sold,
        price,
        total_amount,
        cost_price,
        total_cost,
        profit_loss
    ))

insert_query = """
INSERT INTO car_sales
(
    sale_date,
    car_model,
    brand,
    region,
    units_sold,
    price,
    total_amount,
    cost_price,
    total_cost,
    profit_loss
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

cursor.executemany(insert_query, data)

connection.commit()

print("5000 sales records inserted successfully!")

cursor.close()
connection.close()