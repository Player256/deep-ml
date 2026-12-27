import math

def surprise(heads, flips):
    # heads: how many of the flips came up heads
    # flips: how many times the coin was flipped
    # return 1 if a fair coin would do this easily, near 0 if it's very surprising
    distance = abs(heads - flips / 2)
    extreme = 0

    for k in range(flips + 1):
        if abs(k - flips / 2) >= distance:
            extreme += math.comb(flips, k)

    return extreme / (2 ** flips)
