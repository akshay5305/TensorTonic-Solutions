import numpy as np
import scipy
def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # x=np.asarray(x,dtype=float)
    # y=np.asarray(y,dtype=float)
    # Write code here
    
    #  way 1: using direct manhattan library 
    # from scipy.spatial.distance import cityblock
    # distance=cityblock(x,y)
    # return distance

    #way 2:using np and conversion to array 
    # distance=np.sum(np.abs(x-y))
    # return distance

    # way 3: using np directly
    return np.sum(abs(np.array(x)-np.array(y)))
  
    
    
    
    

    
            
    pass