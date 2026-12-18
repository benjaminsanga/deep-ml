import numpy as np

def is_linearly_independent(vectors: list[list[float]]) -> bool:
    """
    Check if a set of vectors is linearly independent.
    
    Args:
        vectors: List of vectors, where each vector is a list of floats.
                 All vectors must have the same dimension.
        
    Returns:
        True if vectors are linearly independent, False otherwise.
    """
    # Empty set is considered linearly independent
    if len(vectors) == 0:
        return True
    
    try:
        A = np.array(vectors, dtype=float)
    except ValueError:
        # Vectors have different lenghts
        return False
    
    if A.ndim != 2:
        return False
    
    n_vectors, dimension = A.shape

    if n_vectors > dimension:
        return False

    # Vectors are linearly independent iff rank equals number of vectors
    rank = np.linalg.matrix_rank(A)
    return rank == n_vectors
