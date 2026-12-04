def expected_empty(customers, popularity):
    # customers: how many customers come in tonight
    # popularity: popularity[i] is the chance a customer picks table i (they add up to 1)
    # return how many tables nobody picks, on average
    expected = 0

    for p in popularity:
        expected += (1 - p) ** customers

    return expected
