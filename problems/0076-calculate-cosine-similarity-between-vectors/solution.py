import numpy as np

def cosine_similarity(v1, v2):
    v1 = np.asarray(v1, dtype=float)
    v2 = np.asarray(v2, dtype=float)

    if v1.ndim != 1 or v2.ndim != 1 or v1.shape != v2.shape or v1.size == 0:
        return None

    dot = 0.0
    for i in range(len(v1)):
        dot += v1[i] * v2[i]

    norm_v1 = np.sqrt(np.sum(v1 ** 2))
    norm_v2 = np.sqrt(np.sum(v2 ** 2))

    if norm_v1 == 0.0 or norm_v2 == 0.0:
        return None

    final = dot / (norm_v1 * norm_v2)

    return round(float(final), 3)