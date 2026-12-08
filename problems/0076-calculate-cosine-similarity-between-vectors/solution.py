import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    if v1.shape != v2.shape or v1.size == 0:
        return None

    dot_product = np.dot(v1, v2)
    
    norm_v1 = np.sqrt(sum(v1**2))
    norm_v2 = np.sqrt(sum(v2 ** 2))

    if norm_v1 == 0 or norm_v2 ==0:
        return None

    final =  dot_product / (norm_v1 * norm_v2)

    return final