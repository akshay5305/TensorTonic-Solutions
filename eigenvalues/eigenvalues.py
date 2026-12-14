import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    v=np.asarray(matrix,dtype=float)
    eigval=np.linalg.eigvals(v)
    return np.sort(eigval)
    
    # Write code here
    pass