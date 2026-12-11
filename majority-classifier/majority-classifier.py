import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    freq = {}

    for label in y_train:
        freq[label] = freq.get(label, 0) + 1

    # Find majority label
    majority = max(freq, key=freq.get)

    # Predict the same label for every test sample
    predictions = np.full(len(X_test), majority, dtype=int)

    return predictions
    pass