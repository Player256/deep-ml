import numpy as np

def keep_dims(points, labels):
    real = points[labels == 0]
    fake = points[labels == 1]

    # Calculate means for every column
    mean_real = np.mean(real, axis=0)
    mean_fake = np.mean(fake, axis=0)

    # Calculate variances for every column
    var_real = np.var(real, axis=0)
    var_fake = np.var(fake, axis=0)

    # Fisher score for every column
    scores = (mean_fake - mean_real)**2 / (var_real + var_fake + 1e-10)

    # Keep the 10 columns with highest scores
    top_10 = np.argsort(scores)[-10:]

    return sorted(top_10.tolist())