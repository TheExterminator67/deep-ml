import numpy as np

def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    
    det = np.linalg.det(matrix)

    trace = 0
    for i in range(len(matrix)):
        trace += matrix[i][i]
    return det, trace    
