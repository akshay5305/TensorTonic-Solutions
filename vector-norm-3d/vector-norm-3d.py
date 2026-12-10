import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
  
    v=np.asarray(v)
    if v.ndim==1:
        return np.linalg.norm(v)

    
    return np.linalg.norm(v,axis=1)
    # Write code here
    pass