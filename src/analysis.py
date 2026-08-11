def monthly_analysis(df):
    monthly_data = df.copy()
    monthly_data["month"] = monthly_data["sale_date"].dt.to_period("M")

    monthly_data = monthly_data.groupby("month").agg(
        total_units=("units_sold", "sum"),
        total_sales=("total_amount", "sum"),
        total_cost=("total_cost", "sum"),
        profit_loss=("profit_loss", "sum")
    ).reset_index()

    return monthly_data


def quarterly_analysis(df):
    quarterly_data = df.copy()

    quarterly_data["year"] = quarterly_data["sale_date"].dt.year
    quarterly_data["quarter"] = quarterly_data["sale_date"].dt.quarter

    quarterly_data = quarterly_data.groupby(
        ["year", "quarter"]
    ).agg(
        total_units=("units_sold", "sum"),
        total_sales=("total_amount", "sum"),
        total_cost=("total_cost", "sum"),
        profit_loss=("profit_loss", "sum")
    ).reset_index()

    return quarterly_data


def yearly_analysis(df):
    yearly_data = df.copy()

    yearly_data["year"] = yearly_data["sale_date"].dt.year

    yearly_data = yearly_data.groupby("year").agg(
        total_units=("units_sold", "sum"),
        total_sales=("total_amount", "sum"),
        total_cost=("total_cost", "sum"),
        profit_loss=("profit_loss", "sum")
    ).reset_index()

    return yearly_data


def brand_analysis(df):
    brand_data = df.groupby("brand").agg(
        total_units=("units_sold", "sum"),
        total_sales=("total_amount", "sum"),
        total_cost=("total_cost", "sum"),
        profit_loss=("profit_loss", "sum")
    ).reset_index()

    return brand_data