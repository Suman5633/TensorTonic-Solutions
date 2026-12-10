def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    # Consider only the first k recommendations
    top_k = recommended[:k]

    # Count relevant items in the top k recommendations
    relevant_count = len(set(top_k) & set(relevant))

    # Calculate precision and recall
    precision = relevant_count / k
    recall = relevant_count / len(relevant)

    return [precision, recall]
    pass