import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    # Write code here
    points = np.asarray(points, dtype=float)
    x = points[..., 0]
    y = points[..., 1]
    z = points[..., 2]
    x_new = x * np.cos(theta) - y * np.sin(theta)
    y_new = x * np.sin(theta) + y * np.cos(theta)
    return np.stack((x_new, y_new, z), axis=-1)
    pass