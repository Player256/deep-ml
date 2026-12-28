import numpy as np

def step(grad, lr):
    max_norm = 5.0

    grad_norm = np.linalg.norm(grad)

    scale = min(1.0, max_norm / grad_norm)

    return -lr * grad * scale