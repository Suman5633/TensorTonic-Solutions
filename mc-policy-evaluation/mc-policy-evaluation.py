import numpy as np

def mc_policy_evaluation(episodes: list, gamma: float, n_states: int) -> np.ndarray:
    """
    Returns the state values as a NumPy array.
    """
    # Write code here
    values = np.zeros(n_states)
    counts = np.zeros(n_states)

    for episode in episodes:
        G = 0
        returns = []

        # Calculate discounted returns backwards
        for state, reward in reversed(episode):
            G = reward + gamma * G
            returns.append((state, G))

        # Process in chronological order
        returns.reverse()

        visited = set()

        for state, G in returns:
            if state not in visited:
                values[state] += G
                counts[state] += 1
                visited.add(state)

    # Average returns for each state
    for state in range(n_states):
        if counts[state] > 0:
            values[state] /= counts[state]

    return values
    pass