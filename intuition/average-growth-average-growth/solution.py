def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    sinee = 1
    for element in factors:
        sinee *= element
    return (sinee) ** (1/len(factors))
    pass
