from src.read_data import read_data
from src.analysis import (
    monthly_analysis,
    quarterly_analysis,
    yearly_analysis,
    brand_analysis
)
from src.visualization import (
    monthly_sales_chart,
    quarterly_sales_chart,
    yearly_sales_chart,
    brand_sales_pie_chart,
    sales_histogram,
    yearly_profit_chart,
    monthly_profit_chart,
    brand_profit_chart
)


def main():

    df = read_data()

    monthly_data = monthly_analysis(df)
    quarterly_data = quarterly_analysis(df)
    yearly_data = yearly_analysis(df)
    brand_data = brand_analysis(df)

    monthly_sales_chart(monthly_data)
    quarterly_sales_chart(quarterly_data)
    yearly_sales_chart(yearly_data)
    brand_sales_pie_chart(brand_data)
    sales_histogram(df)
    yearly_profit_chart(yearly_data)
    monthly_profit_chart(monthly_data)
    brand_profit_chart(brand_data)

    print("All analysis and charts completed successfully!")


if __name__ == "__main__":
    main()