import numpy as np

def main_direction(points):
    points = np.array(points)

    # 1. Center the points around their mean
    centered = points - np.mean(points, axis=0)

    # 2. Calculate the covariance matrix
    cov = np.cov(centered, rowvar=False)

    # 3. Calculate eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eigh(cov)

    # 4. Find the eigenvector with the largest eigenvalue
    direction = eigenvectors[:, np.argmax(eigenvalues)]

    # 5. Return a unit vector
    return direction