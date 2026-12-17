def gae(rewards: list, values: list, gamma: float, lam: float) -> list:
    """
    Returns the generalized advantage estimate at every timestep.
    """
    # Write code here
    n = len(rewards)

    advantages = [0.0] * n

    # Calculate TD errors and advantages backwards
    next_advantage = 0.0

    for t in range(n - 1, -1, -1):

        delta = rewards[t] + gamma * values[t + 1] - values[t]

        advantages[t] = delta + gamma * lam * next_advantage

        next_advantage = advantages[t]

    return advantages
    pass