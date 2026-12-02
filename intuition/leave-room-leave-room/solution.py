import numpy as np
import math

def safety(points, labels, line):
    # points: [x, y] for each animal
    # labels: +1 for a sheep, -1 for a goat
    # line: [w1, w2, b], the fence w1*x + w2*y + b = 0 (positive side = sheep)
    # return how safely the fence separates them, negative if any are on the wrong side
    points, labels = np.array(points), np.array(labels)
    w1, w2, b = line
    scores = w1 * points[:, 0] + w2 * points[:, 1] + b
    margins = labels * scores / math.hypot(w1, w2)
    return np.min(margins)

