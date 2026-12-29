def gamestate(board):
    count_of_x = sum(row.count('X') for row in board)
    count_of_o = sum(row.count('O') for row in board)

    if count_of_o > count_of_x:
        raise ValueError("Wrong turn order: O started")
    if count_of_x - count_of_o > 1:
        raise ValueError("Wrong turn order: X went twice")

    lines = [
        *board,
        *[[board[r][c] for r in range(3)] for c in range(3)],
        [board[i][i] for i in range(3)],
        [board[i][2 - i] for i in range(3)],
    ]

    winners = {line[0] for line in lines if len(set(line)) == 1 and line[0] != ' '}

    if (
        len(winners) > 1
        or ("X" in winners and count_of_x != count_of_o + 1)
        or ("O" in winners and count_of_x != count_of_o)
    ):
        raise ValueError("Impossible board: game should have ended after the game was won")

    if winners:
        return "win"
    if count_of_x + count_of_o == 9:
        return "draw"
    return "ongoing"
