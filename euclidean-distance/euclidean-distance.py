import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    #way 1:
    # distance=np.sqrt(np.sum((np.array(x)-np.array(y))**2))
    # return distance
    # way 2:
    from scipy.spatial.distance import euclidean
    return euclidean(x,y)
    pass