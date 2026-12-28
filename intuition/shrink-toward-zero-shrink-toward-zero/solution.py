import numpy as np
def careful_slope(xs, ys, caution):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # caution >= 0: how much to distrust a slope built on little evidence
    # return the slope of the line y = slope * x
    xs, ys = np.array(xs), np.array(ys)
    return np.sum(xs*ys) / (np.sum(xs**2) + caution)
