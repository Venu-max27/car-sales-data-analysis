# Car Sales Data Analysis Project

## 2021–2025

## 1. Project Overview

The Car Sales Data Analysis Project analyzes car sales data from 2021 to 2025. The project contains 5,000 sales records stored in a MariaDB database.

Python is used to connect to the database, read the data, perform data analysis using Pandas, and create visualizations using Matplotlib.

The project analyzes sales performance at monthly, quarterly, yearly, and brand levels. It also analyzes total cost and profit/loss.


## 2. Project Objectives

The main objectives of this project are:

- Store and manage car sales data using MariaDB.
- Connect the database with Python.
- Read 5,000 sales records using Python.
- Analyze monthly sales.
- Analyze quarterly sales.
- Analyze yearly sales.
- Compare sales performance between car brands.
- Analyze profit and loss.
- Create different charts for data visualization.
- Organize the Python project into separate modules.
- Run the complete project using main.py.


## 3. Dataset Information

The project uses car sales data covering the period from 2021 to 2025.

### Dataset Summary

| Item | Details |
|---|---|
| Total Records | 5,000 |
| Time Period | 2021–2025 |
| Monthly Records | 60 |
| Quarterly Records | 20 |
| Yearly Records | 5 |
| Number of Brands | 7 |

### Main Dataset Columns

- `sale_date` – Date of the car sale
- `car_model` – Model of the car
- `brand` – Car brand
- `region` – Sales region
- `units_sold` – Number of units sold
- `price` – Price of the car
- `total_amount` – Total sales amount
- `cost_price` – Cost price
- `total_cost` – Total cost
- `profit_loss` – Profit or loss from the sale

## 4. Technologies and Tools Used

The following technologies and tools were used in this project:

- **MariaDB** – Used to store and manage the car sales database.
- **DbVisualizer** – Used to connect to the database and execute SQL queries.
- **Python** – Used for data processing and project development.
- **Pandas** – Used for reading, grouping, aggregating, and analyzing data.
- **MySQL Connector/Python** – Used to connect Python with MariaDB.
- **Matplotlib** – Used to create data visualizations.
- **Visual Studio Code** – Used as the development environment.


## 5. Database Analysis

The car sales data was stored in a MariaDB database named `car_sales_project`.

SQL queries were used to verify the data and perform aggregated analysis.

The data was analyzed at three time levels:

### Monthly Analysis

The sales data was grouped by month.

This produced 60 monthly records covering January 2021 to December 2025.

The monthly analysis includes:

- Total units sold
- Total sales
- Total cost
- Profit/loss

### Quarterly Analysis

The data was grouped by year and quarter.

This produced 20 quarterly records covering 2021 to 2025.

### Yearly Analysis

The data was grouped by year.

This produced 5 yearly records:

- 2021
- 2022
- 2023
- 2024
- 2025

### Brand Analysis

The data was grouped by car brand.

The project contains 7 brands and compares their:

- Total units sold
- Total sales
- Total cost
- Profit/loss

## 6. Python Project Structure

The project is organized into separate Python modules so that each module has a specific responsibility.

### `src/read_data.py`

This module connects Python to the MariaDB database and reads the car sales data.

It:

- Establishes the database connection.
- Executes the SQL query.
- Reads the records into a Pandas DataFrame.
- Converts the `sale_date` column into a date format.
- Returns the DataFrame for further analysis.

The module successfully reads all 5,000 records.

### `src/analysis.py`

This module performs the main data analysis.

It contains functions for:

- Monthly analysis
- Quarterly analysis
- Yearly analysis
- Brand-wise analysis

Each analysis calculates:

- Total units sold
- Total sales
- Total cost
- Profit/loss

### `src/visualization.py`

This module is responsible for creating and saving the charts.

The charts generated include:

- Monthly sales chart
- Quarterly sales chart
- Yearly sales chart
- Brand-wise sales pie chart
- Sales distribution histogram
- Yearly profit/loss chart
- Monthly profit/loss chart
- Brand-wise profit/loss chart

The generated charts are saved inside the `charts` folder.

### `main.py`

This is the main entry point of the project.

It connects all the modules together.

The overall workflow is:

    Database
        ↓
    Read Data
        ↓
    Data Analysis
        ↓
    Visualization
        ↓
    Charts

Running `main.py` executes the complete analysis and chart-generation process.


## 7. Data Analysis Methods

The project uses Pandas grouping and aggregation to analyze the sales data.

### Monthly Analysis

Sales records are grouped according to month to identify monthly sales and profit/loss trends.

### Quarterly Analysis

Sales records are grouped according to year and quarter to compare quarterly performance.

### Yearly Analysis

Sales records are grouped by year to identify long-term sales and profit/loss trends.

### Brand-wise Analysis

Sales records are grouped by brand to compare the performance of different car brands.

### Profit/Loss Calculation

Profit/loss is analyzed using the relationship between total sales and total cost.

Profit/loss helps determine the financial performance of the sales.

## 8. Data Visualizations

The project generates eight visualizations.

### 1. Monthly Sales Chart

A line chart is used to show the monthly sales trend from 2021 to 2025.

File:

`charts/monthly_sales.png`

### 2. Quarterly Sales Chart

A bar chart is used to compare sales revenue across different quarters.

File:

`charts/quarterly_sales.png`

### 3. Yearly Sales Chart

A bar chart is used to compare total sales for each year.

File:

`charts/yearly_sales.png`

### 4. Brand-wise Sales Pie Chart

A pie chart is used to show the percentage contribution of each brand to total sales.

File:

`charts/brand_sales_pie.png`

### 5. Sales Distribution Histogram

A histogram is used to understand the distribution of individual sales amounts.

File:

`charts/sales_histogram.png`

### 6. Yearly Profit/Loss Chart

A bar chart is used to compare yearly profit/loss.

File:

`charts/yearly_profit_loss.png`

### 7. Monthly Profit/Loss Chart

A line chart is used to show the monthly profit/loss trend.

File:

`charts/monthly_profit_loss.png`

### 8. Brand-wise Profit/Loss Chart

A bar chart is used to compare profit/loss between car brands.

File:

`charts/brand_profit_loss.png`

## 9. Project Execution

The complete project was tested by running the main Python file from the project terminal.

Command used:

```text
python main.py


## 10. Conclusion

The Car Sales Data Analysis Project successfully demonstrates how a relational database can be connected with Python for data analysis and visualization.

The project processes 5,000 car sales records covering five years from 2021 to 2025.

Using MariaDB, Python, Pandas, and Matplotlib, the project analyzes sales at monthly, quarterly, yearly, and brand levels. Profit/loss analysis was also included to provide a better understanding of business performance.

The project follows a modular structure, making the code easier to understand, test, and maintain.

The complete workflow was successfully executed through `main.py`, and all required charts were generated and saved in the `charts` folder.

Car Sales Data Analysis Project
│
├── 1. Project Overview
├── 2. Project Objectives
├── 3. Dataset Information
├── 4. Technologies and Tools Used
├── 5. Database Analysis
├── 6. Python Project Structure
├── 7. Data Analysis Methods
├── 8. Data Visualizations
├── 9. Project Execution
└── 10. Conclusion