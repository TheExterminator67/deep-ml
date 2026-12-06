import numpy as np

def compressed_row_sparse_matrix(dense_matrix):

    vals = []
    for row in dense_matrix:
        for num in row:
            if num != 0:
                vals.append(num)

    col_idx = []
    for row in dense_matrix:
        for i, num in enumerate(row):
            if num != 0:
                col_idx.append(i)



    row_ptr =[0]
    count = 0
    for row in dense_matrix:
        for num in row:
            if num!= 0:
                count += 1
        row_ptr.append(count)


    return vals, col_idx, row_ptr