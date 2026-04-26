def fine(extra_Days):
    fine = 0
    for day in range(1, extra_Days + 1):
        if day <= 7:
            fine += 10
        elif day <= 14:
            fine += 10*2
        elif day <= 21:
            fine += 10*3
        else:
            fine += 10*4
    return fine