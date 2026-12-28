import numpy as np

def steps(slopes_seen, step_size):
    result = []

    for slopes in slopes_seen:
        slopes = np.array(slopes)

        mean_gradient = np.mean(slopes)
        rms_gradient = np.sqrt(np.mean(slopes ** 2))

        if rms_gradient == 0:
            step = 0
        else:
            step = -step_size * mean_gradient / rms_gradient

        result.append(step)

    return np.array(result)