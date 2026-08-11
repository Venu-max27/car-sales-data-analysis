import pandas as pd
import mysql.connector


def read_data():
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="database123",
        database="car_sales_project"
    )

    query = """
    SELECT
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
    FROM car_sales
    ORDER BY sale_date;
    """

    df = pd.read_sql(query, connection)

    connection.close()

    df["sale_date"] = pd.to_datetime(df["sale_date"])

    print("Data read successfully!")
    print("Number of records:", len(df))

    return df
