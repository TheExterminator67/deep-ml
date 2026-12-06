import numpy as np

def make_diagonal(x):
    
    n = len(x)
    diag = []

    for i in range(n):
        row =[]
        for j in range(n):
            if i == j:
                row.append(x[i])
            else:
                row.append(0)

        diag.append(row)

    return diag


    

