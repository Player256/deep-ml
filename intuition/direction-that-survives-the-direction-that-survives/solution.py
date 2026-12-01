import numpy as np

def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year

    pond = start / np.sum(start)

    for _ in range(1000):
        next_pond = rule @ pond

        growth = np.sum(next_pond)
        next_pond = next_pond / growth

        if np.allclose(next_pond, pond):
            pond = next_pond
            break

        pond = next_pond

    return pond, growth