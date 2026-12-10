import numpy as np

def phi_transform(data: list[float], degree: int) -> list[list[float]]:
   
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



    