import numpy as np

def go_group_liberties(board: list, row: int, col: int) -> tuple:
    """
    Returns: a tuple of two sorted coordinate lists: group and liberties.
    """
    pass
    board = np.array(board)

    n = len(board)
    color = board[row][col]

    group = set()
    liberties = set()

    visited = set()

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    def dfs(r, c):

        visited.add((r, c))
        group.add((r, c))

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            # Check board boundaries
            if 0 <= nr < n and 0 <= nc < n:

                # Same colour stone
                if board[nr][nc] == color:

                    if (nr, nc) not in visited:
                        dfs(nr, nc)

                # Empty position
                elif board[nr][nc] == 0:

                    liberties.add((nr, nc))

    dfs(row, col)

    # Sort coordinates
    group = sorted(group)
    liberties = sorted(liberties)

    return (group, liberties)