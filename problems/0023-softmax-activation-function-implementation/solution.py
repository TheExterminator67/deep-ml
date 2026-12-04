import math

def softmax(scores: list[float]) -> list[float]:

    max_vals = max(scores)
    exp_vals = []
    for score in scores:
        exp = math.exp(score - max_vals)
        exp_vals.append(exp)
    
    probability = []
    sum_exp = sum(exp_vals)
    for score in exp_vals:
        p = score / sum_exp
        probability.append(p)

    return probability