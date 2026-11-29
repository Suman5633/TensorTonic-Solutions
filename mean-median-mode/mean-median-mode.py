from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = float(np.mean(x))
    median = float(np.median(x))
    freq = Counter(x)
    max_freq = max(freq.values())
    mode = min(num for num, count in freq.items()
              if count == max_freq)
    return {
        "mean" : mean,
        "median" : median,
        "mode" : float(mode)
    }
    pass