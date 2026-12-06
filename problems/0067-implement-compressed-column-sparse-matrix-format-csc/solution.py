def compressed_col_sparse_matrix(dense_matrix):

    vals = []
    for col in zip(*dense_matrix):
        for num in col:
            if num != 0:
                vals.append(num)

    row_idx = []
    for row in zip(*dense_matrix):
        for i, num in enumerate(row):
            if num != 0:
                row_idx.append(i)

    col_ptr = [0]
    count = 0
    for col in zip(*dense_matrix):
        for num in col:
            if num != 0:
                count += 1
        col_ptr.append(count)

    return vals, row_idx, col_ptr
            
