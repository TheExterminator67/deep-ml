def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    minimum = min(x)
    maximum = max(x)

    if maximum == minimum:
        return [0.0] * len(x)

    elements = []
    for val in x:
        scale = (val - minimum) / (maximum - minimum)
        elements.append(scale)

    return elements  