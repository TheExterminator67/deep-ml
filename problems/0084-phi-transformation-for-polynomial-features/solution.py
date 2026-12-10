import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
    """
    Perform a Phi Transformation to map input features into a higher-dimensional space by generating polynomial features.

    Args:
        data (list[float]): A list of numerical values to transform.
        degree (int): The degree of the polynomial expansion.

    """
    if degree < 0:
        return []

    transform = []
    for x in data:
        features = []
        for i in range(degree + 1):
            power =  np.power(x, i)

            features.append(power)
        transform.append(features)

    return transform



    