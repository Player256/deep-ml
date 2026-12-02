import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    
    scores = np.array(scores)
    exp_scores = np.exp(scores)

    return exp_scores / np.sum(exp_scores)
