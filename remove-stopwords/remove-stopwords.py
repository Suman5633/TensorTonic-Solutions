def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    stop_set = set(stopwords)

    result = []

    for word in tokens:
        if word not in stop_set:
            result.append(word)

    return result
    pass