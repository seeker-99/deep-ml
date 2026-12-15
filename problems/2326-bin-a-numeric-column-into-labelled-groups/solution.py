import pandas as pd


def count_by_band(df, edges, labels):
    bands = pd.cut(df['age'], bins=edges, labels=labels, right=False)
    
    counts = bands.value_counts()
    
    result = pd.DataFrame({
        'band': labels,
        'count': counts.reindex(labels).values
    })
    return result
