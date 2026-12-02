import numpy as np

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    scores = np.asarray(scores, dtype=np.float64)
    shifted_scores = scores - np.max(scores)
    exp_scores = np.exp(shifted_scores)
    return exp_scores / np.sum(exp_scores)
