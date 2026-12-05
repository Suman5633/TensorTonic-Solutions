import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    arr = np.asarray(v)
    result = np.sqrt(np.sum(arr ** 2, axis=-1))

    if arr.ndim == 1:
        return float(result)

    return result
    pass