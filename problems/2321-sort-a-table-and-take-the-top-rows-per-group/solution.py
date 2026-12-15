import pandas as pd


def top_products_per_store(df, n):
    result = df.sort_values(
        ['store', 'units', 'product'],
        ascending=[True, False, True]
    )

    result = result.groupby('store').head(n)

    return result[['store', 'product', 'units']].reset_index(drop=True)