
import pandas as pd

def add_previous_day(df):
    result = df.sort_values(['store', 'date']).copy()

    result['prev_sales'] = result.groupby('store')['sales'].shift(1)

    result['change'] = result['sales'] - result['prev_sales']

    result['pct_change'] = (
        100 * result['change'] / result['prev_sales']
    )

    return result
