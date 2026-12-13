import numpy as np

def triplet_loss(anchor: list, positive: list, negative: list, margin: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    anchor = np.array(anchor)
    positive = np.array(positive)
    negative = np.array(negative)

    # Squared Euclidean distances
    pos_dist = np.sum((anchor - positive) ** 2, axis=-1)
    neg_dist = np.sum((anchor - negative) ** 2, axis=-1)

    # Calculate triplet loss
    loss = np.maximum(0, pos_dist - neg_dist + margin)

    # Return mean loss as Python float
    return float(np.mean(loss))
    pass