import pandas as pd


def join_orders_to_customers(orders, customers):
    """Left join orders to customers on customer_id and add a True/False matched column."""
    
    joined = orders.merge(customers, on="customer_id", how="left", indicator = True)
    joined['matched'] = joined['_merge'] == 'both'
    joined = joined.drop(columns=['_merge'])
    return joined
    
