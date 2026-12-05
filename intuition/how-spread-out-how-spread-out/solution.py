def spread(values):
    mean = sum(values) / len(values)

    squared_gaps = 0
    for x in values:
        squared_gaps += (x - mean) ** 2

    return (squared_gaps / len(values)) ** 0.5