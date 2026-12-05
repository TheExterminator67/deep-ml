import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    
    probabilities = []
    for row in features:
        z = bias
        for w,x in zip(weights, row):
            z += w * x

        sigmoid = (1/ (1 + math.exp(-z)))
        probabilities.append(sigmoid)



    squared_error =[]
    for t, p in zip(labels, probabilities):
        power = math.pow(p - t, 2)
        squared_error.append(power)

    mse = math.fsum(squared_error) / len(labels)



    return probabilities, mse