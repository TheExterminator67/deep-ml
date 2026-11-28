def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    rows = len(matrix)
    cols = len(matrix[0])
    means = []


    if mode == "row":
        for row in matrix:
            means.append(sum(row) / cols)

    elif mode == "column":
        for c in range(cols):
            col_sum = sum(matrix[r][c] for r in range(rows))
            means.append(col_sum / rows)

    


    return means