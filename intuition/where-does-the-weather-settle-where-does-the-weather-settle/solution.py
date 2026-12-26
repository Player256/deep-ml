import numpy as np
def long_run_shares(tomorrow):
    # tomorrow: tomorrow[i][j] is the chance tomorrow is weather j when today is weather i (a numpy array, each row adds up to 1)
    # return the long-run share of days in each weather, in the table's order, adding up to 1, e.g. [0.6, 0.4]
    shares = np.zeros(tomorrow.shape[0])
    shares[0] = 1.0
    for _ in range(100):
        shares = shares @ tomorrow
    return shares
