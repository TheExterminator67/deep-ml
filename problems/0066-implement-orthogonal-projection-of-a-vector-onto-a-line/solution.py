
def orthogonal_projection(v, L):

    dot_vL = 0
    dot_LL = 0
    for i in range(len(L)):
        dot_vL += v[i] * L[i]
        dot_LL += L[i] * L[i]

    scalar = dot_vL / dot_LL    

    result = []
    for i in range(len(L)):
        result.append(round(scalar * L[i],3))
    return result