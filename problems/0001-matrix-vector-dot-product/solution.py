def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:

    if not a:
        return -1
        
    result = []
    for row in a:
        if len(row) != len(b):
            return -1
        result.append(sum(x * y for x, y in zip(row, b)))
        
    return result

    pass