def wobble_of_average(spread, n):
    # spread: how much one person's answer wobbles, in points (a standard deviation)
    # n: how many people the poll averages
    return spread / n**0.5
    # return how much the poll's result wobbles
    pass
