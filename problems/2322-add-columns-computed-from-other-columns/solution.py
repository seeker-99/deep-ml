import pandas as pd
import numpy as np

def add_order_columns(df, country_names):
    result = df.copy()

    result['total'] = result['quantity'] * result['unit_price']

    result['size'] = result['total'].apply(
        lambda x: 'large' if x >= 100 else 'small'
    )

    result['country'] = result['country_code'].map(country_names).fillna('Other')

    return result