def label_encode_ordinal(values: list, order: list) -> list:
    
    mapping = {}
    index = 0
    for label in order:
        mapping[label] = index
        index += 1

    encoded = []
    for val in values:
        if val in mapping:
            num = mapping[val]
            encoded.append(num)
        else:
            encoded.append(-1)
        
    return encoded

    