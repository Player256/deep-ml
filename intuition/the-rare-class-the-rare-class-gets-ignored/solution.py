import numpy as np

def weights(labels):
    # labels: each payment's kind, 0 for honest and 1 for fraud (some shops have a kind 2 too) (a numpy array)
    # return one weight per payment: how much its mistake counts when the model trains
    classes, counts = np.unique(labels, return_counts=True)
    n = len(labels)
    k = len(classes)
    class_weights = n / (k*counts)

    return np.array([
        class_weights[np.where(classes==label)[0][0]]
        for label in labels
    ])
