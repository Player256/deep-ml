import numpy as np
def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average
    predicted_error = sum((a-p)**2 for a,p in zip(actual, predicted))
    am = np.mean(actual)
    baseline_error = sum((a-am)**2 for a in actual)
    return 1 - predicted_error / baseline_error
