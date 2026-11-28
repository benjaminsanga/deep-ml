import numpy as np

def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    if len(matrix) == 0:
        return -1
    determinant = np.linalg.det(matrix)
    trace = np.trace(matrix)

    return (determinant, trace)