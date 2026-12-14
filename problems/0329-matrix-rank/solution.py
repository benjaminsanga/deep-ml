import numpy as np

def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    """
    Compute the rank of a matrix.
    
    Args:
        A: Input matrix of shape (m, n)
        tol: Tolerance for considering values as zero
    
    Returns:
        The rank of the matrix (integer)
    """
    A = np.array(A, copy=True, dtype=float)

    m, n = A.shape
    rank = 0
    for col in range(n):
        if rank >= m:
            break

        pivot_row = None
        for r in range(rank, m):
            if abs(A[r, col]) > tol:
                pivot_row = r
                break

        if pivot_row == None:
            continue
            
        # swap pivot row with current rank
        A[[rank, pivot_row]] = A[[pivot_row, rank]]

        for r in range(rank + 1, m):
            factor = A[r, col] / A[rank, col]
            A[r, col:] -= factor * A[rank, col:]

        rank += 1
            
    return rank