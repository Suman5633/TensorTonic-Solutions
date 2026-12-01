import numpy as np

def chi2_independence(C: list) -> dict:
    """
    Returns a dictionary with chi2 and expected.
    """
    # Write code here
    observed = np.array(C, dtype=float)

    # Calculate row totals and column totals
    row_totals = np.sum(observed, axis=1)
    col_totals = np.sum(observed, axis=0)

    # Calculate grand total
    N = np.sum(observed)

    # Calculate expected frequencies
    expected = np.outer(row_totals, col_totals) / N

    # Calculate chi-square statistic
    chi2 = np.sum((observed - expected) ** 2 / expected)

    return {
        "chi2": float(chi2),
        "expected": expected
    }
    pass