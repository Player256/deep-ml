import numpy as np

def chances(scores, temperature):
    # scores: one number per word, higher = more likely
    # temperature: how bold to be (1 = the model as it is)
    # return one chance per word
    scores = np.array(scores)
    exp_scores = np.exp(scores / temperature)
    res = exp_scores / np.sum(exp_scores)
    return res
