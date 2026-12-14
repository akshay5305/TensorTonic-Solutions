import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    v=np.asarray(matrix,dtype=float)

    if norm_type=='l1':
        magnitude=np.sum(v,axis=axis,keepdims=True)
    elif norm_type=='l2':
        magnitude=np.sqrt(np.sum(v**2,axis=axis,keepdims=True))
    elif norm_type=='max':
        magnitude=np.max(v,axis=axis,keepdims=True)
    else:
        return "foff"

    return np.divide(v,magnitude,out=np.zeros_like(v),where=magnitude!=0)
        
        
        
        
    
    
    # Write code here
    pass