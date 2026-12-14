import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    # Write code here
    v=np.asarray(v,dtype=float)
    magnitude=np.sqrt(np.sum(v**2,axis=-1,keepdims=True))

    return np.divide(v,magnitude,out=np.zeros_like(v), where=magnitude!=0)
    pass