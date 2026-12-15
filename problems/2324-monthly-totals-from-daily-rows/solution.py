import pandas as pd


def monthly_totals(df):
    result = df.copy()

    result['date'] = pd.to_datetime(result['date'])
    result['month'] = result['date'].dt.to_period('M')

    totals = result.groupby('month')['amount'].sum()

    all_months = pd.period_range(
        start=result['month'].min(),
        end=result['month'].max(),
        freq='M'
    )

    totals = totals.reindex(all_months, fill_value=0)

    return pd.DataFrame({
        'month': totals.index.astype(str),
        'total': totals.values
    })