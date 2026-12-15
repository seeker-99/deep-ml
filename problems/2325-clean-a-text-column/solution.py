import pandas as pd


def clean_products(df, keyword):
    result = df.copy()

    parts = result['label'].str.split(':', expand=True)

    result['category'] = parts[0].str.strip().str.lower()

    result['name'] = (
        parts[1]
        .str.replace('_', ' ', regex=False)
        .str.strip()
        .str.title()
    )

    result = result[
        result['name'].str.contains(keyword, case=False, regex=False)
    ]

    return result[['sku', 'category', 'name']].reset_index(drop=True)