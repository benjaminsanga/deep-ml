import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    A = np.array(A, dtype=float, copy=True)
    b = np.array(b, dtype=float, copy=True)
    n = A.shape[0]

    Ab = np.hstack([A, b.reshape(-1, 1)])

    for col in range(n):

        pivot_row = np.argmax(np.abs(Ab[col:, col])) + col

        if pivot_row != col:

            Ab[[col, pivot_row]] = Ab[[pivot_row, col]]

        if abs(Ab[col, col]) < 1e-12:
            raise ValueError("Matrix is singular")

        for row in range(col + 1, n):
            factor = Ab[row, col] / Ab[col, col]
            Ab[row, col:] -= factor * Ab[col, col:]

    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (Ab[i, -1] - np.dot(Ab[i, i+1:n], x[i+1:n])) / Ab[i, i]

    
    return x

