import numpy as np

def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    
    if len(matrix) == 0:
        return -1
    
    determinant = np.linalg.det(matrix)

    if determinant == 0:
        return None

    return np.linalg.inv(matrix)