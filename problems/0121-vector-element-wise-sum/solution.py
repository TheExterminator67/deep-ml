def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    result = []
    for x, y in zip(a, b):
        if len(a) != len(b):
            return -1
        sume = x+ y
        result.append(sume)
    return result