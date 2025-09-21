def get_pnl_summary(start_date, end_date):
    return {
        "date_range": f"{start_date} to {end_date}",
        "total_sales": 2000.00,
        "total_purchases": 1500.00,
        "cost_of_goods_sold": 1200.00,
        "gross_profit": 800.00,
        "expenses": 200.00,
        "net_profit": 600.00
    }
