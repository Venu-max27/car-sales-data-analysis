import matplotlib.pyplot as plt


def monthly_sales_chart(monthly_data):
    plt.figure(figsize=(12, 6))
    plt.plot(
        monthly_data["month"].astype(str),
        monthly_data["total_sales"]
    )
    plt.title("Monthly Car Sales (2021-2025)")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/monthly_sales.png")
    plt.close()


def quarterly_sales_chart(quarterly_data):
    labels = (
        quarterly_data["year"].astype(str)
        + "-Q"
        + quarterly_data["quarter"].astype(str)
    )

    plt.figure(figsize=(12, 6))
    plt.bar(labels, quarterly_data["total_sales"])
    plt.title("Quarterly Car Sales (2021-2025)")
    plt.xlabel("Quarter")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/quarterly_sales.png")
    plt.close()


def yearly_sales_chart(yearly_data):
    plt.figure(figsize=(10, 6))
    plt.bar(
        yearly_data["year"].astype(str),
        yearly_data["total_sales"]
    )
    plt.title("Yearly Car Sales (2021-2025)")
    plt.xlabel("Year")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("charts/yearly_sales.png")
    plt.close()


def brand_sales_pie_chart(brand_data):
    plt.figure(figsize=(8, 8))
    plt.pie(
        brand_data["total_sales"],
        labels=brand_data["brand"],
        autopct="%1.1f%%"
    )
    plt.title("Brand-wise Sales (2021-2025)")
    plt.tight_layout()
    plt.savefig("charts/brand_sales_pie.png")
    plt.close()


def sales_histogram(df):
    plt.figure(figsize=(10, 6))
    plt.hist(df["total_amount"], bins=20)
    plt.title("Distribution of Car Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("charts/sales_histogram.png")
    plt.close()


def yearly_profit_chart(yearly_data):
    plt.figure(figsize=(10, 6))
    plt.bar(
        yearly_data["year"].astype(str),
        yearly_data["profit_loss"]
    )
    plt.title("Yearly Profit/Loss (2021-2025)")
    plt.xlabel("Year")
    plt.ylabel("Profit/Loss")
    plt.axhline(y=0)
    plt.tight_layout()
    plt.savefig("charts/yearly_profit_loss.png")
    plt.close()


def monthly_profit_chart(monthly_data):
    plt.figure(figsize=(12, 6))
    plt.plot(
        monthly_data["month"].astype(str),
        monthly_data["profit_loss"]
    )
    plt.title("Monthly Profit/Loss (2021-2025)")
    plt.xlabel("Month")
    plt.ylabel("Profit/Loss")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/monthly_profit_loss.png")
    plt.close()


def brand_profit_chart(brand_data):
    plt.figure(figsize=(10, 6))
    plt.bar(
        brand_data["brand"],
        brand_data["profit_loss"]
    )
    plt.title("Profit/Loss by Car Brand (2021-2025)")
    plt.xlabel("Brand")
    plt.ylabel("Profit/Loss")
    plt.axhline(y=0)
    plt.tight_layout()
    plt.savefig("charts/brand_profit_loss.png")
    plt.close()