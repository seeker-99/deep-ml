import pandas as pd


def add_date_parts(df, start, end):
    result = df.copy()

    result['order_date'] = pd.to_datetime(result['order_date'])
    result['ship_date'] = pd.to_datetime(result['ship_date'])

    result['year'] = result['order_date'].dt.year
    result['month'] = result['order_date'].dt.month
    result['weekday'] = result['order_date'].dt.day_name()

    result['days_to_ship'] = (
        result['ship_date'] - result['order_date']
    ).dt.days

    result = result[
        result['order_date'].between(start, end)
    ].copy()

    return result[
        ['order_id', 'order_date', 'ship_date',
         'year', 'month', 'weekday', 'days_to_ship']
    ].reset_index(drop=True)
