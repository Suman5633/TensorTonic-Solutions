import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X, dtype=float)

    # Step 1: Calculate mean of each feature (column)
    mean = np.mean(X, axis=0)

    # Step 2: Center the data
    X_centered = X - mean

    # Step 3: Calculate covariance matrix
    cov = (X_centered.T @ X_centered) / (X.shape[0] - 1)

    return cov

    pass