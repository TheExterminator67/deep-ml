import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:

    elements = np.array(arr, dtype=float).flatten()
    if elements.size ==0:
        return 0.0
    
    if norm_type == 'frobenius' and arr.ndim != 2:
        raise ValueError("Frobenius norm requires a 2D array")

    
    if norm_type == 'l1':
        total = 0.0
        for val in elements:
            total += abs(val)
        return total

    elif norm_type == 'l2':
        l2_total = 0.0
        for val in elements:
            l2_total += val ** 2
        return np.sqrt(l2_total)

    elif norm_type == 'linf':
        linf_total = 0.0
        for val in elements:
            if abs(val) > linf_total:
                linf_total = abs(val)
        return linf_total

    elif norm_type == 'frobenius':
        frob_total = 0.0
        for val in elements:
            frob_total += abs(val) ** 2
        return np.sqrt(frob_total)
    
    else:
        raise ValueError('ValueError')
    