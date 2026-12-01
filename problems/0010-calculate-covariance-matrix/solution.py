import numpy as np

def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    x = np.array(vectors)
    n_samples = x.shape[1]
    centered = x - np.mean(x, axis=1, keepdims=True)
    cov = (centered@centered.T)/(n_samples -1)
    return cov.tolist()

    return []