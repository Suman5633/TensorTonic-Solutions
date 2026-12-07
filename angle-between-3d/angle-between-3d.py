import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    # Convert lists into NumPy arrays
    v = np.array(v, dtype=float)
    w = np.array(w, dtype=float)

    # Calculate magnitudes (Euclidean norms)
    norm_v = np.linalg.norm(v)
    norm_w = np.linalg.norm(w)

    # If either vector is zero
    if norm_v == 0 or norm_w == 0:
        return np.nan

    # Calculate dot product
    dot = np.dot(v, w)

    # Calculate cosine of angle
    cosine = dot / (norm_v * norm_w)

    # Clamp cosine between -1 and 1
    cosine = np.clip(cosine, -1.0, 1.0)

    # Calculate angle in radians
    angle = np.arccos(cosine)

    return float(angle)
    pass