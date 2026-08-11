import mysql.connector

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="database123",
        database="car_sales_project"
    )

    if connection.is_connected():
        print("Database connected successfully!")

    connection.close()

except mysql.connector.Error as e:
    print("Error:", e)