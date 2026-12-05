def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    s = sorted(salaries)
    n = len(salaries)
    if n % 2 == 0:
        return (s[n // 2 - 1] + s[n // 2]) / 2.
    else:
        return s[n//2]
    pass
