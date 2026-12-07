import numpy as np

def accuracy_score(y_true, y_pred):
    
    correct = 0
    for i in range(len(y_pred)):
        if y_true[i] == y_pred[i]:
            correct += 1
    
    accuracy = correct / len(y_pred)
    return accuracy