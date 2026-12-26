import numpy as np
def most_likely_coin(flips, coins):
    # flips: what the magician threw, in order: 1 = heads, 0 = tails (a list)
    # coins: each coin's chance of landing heads, e.g. [0.3, 0.9] (a list)
    # return the position in coins of the coin most likely to have thrown these flips, e.g. 0
    heads = flips.count(1)
    tails = flips.count(0)


    probabilities = [
        heads * np.log(p) + tails * np.log(1 - p)
        for p in coins
    ]

    return probabilities.index(max(probabilities))
