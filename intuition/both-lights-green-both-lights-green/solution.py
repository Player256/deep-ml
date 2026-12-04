def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    cnt = 0
    for item in log:
        if item[0] == item[1] and item[0] == 1:
            cnt += 1
    return cnt / len(log)
