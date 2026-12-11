import numpy as np
import scipy
def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    # using direct manhattan library
    x=np.asarray(x,dtype=float)
    y=np.asarray(y,dtype=float)
    # from scipy.spatial.distance import cityblock
    # distance=cityblock(x,y)
    # return distance
    distance=np.sum(np.abs(x-y))
    return distance
    
    
    

    
            
    pass