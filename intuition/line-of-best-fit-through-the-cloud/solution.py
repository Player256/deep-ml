import numpy as np
def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    xs, ys = np.array(xs), np.array(ys)
    m = ys / xs
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)
