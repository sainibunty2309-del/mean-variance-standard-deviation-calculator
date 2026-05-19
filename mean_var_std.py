import numpy as np

def calculate(list):

    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    arr = np.array(list)

    arr = arr.reshape(3, 3)

    mean = [
        arr.mean(axis=0).tolist(),
        arr.mean(axis=1).tolist(),
        arr.mean().tolist()
    ]

    variance = [
        arr.var(axis=0).tolist(),
        arr.var(axis=1).tolist(),
        arr.var().tolist()
    ]

    standard_deviation = [
        arr.std(axis=0).tolist(),
        arr.std(axis=1).tolist(),
        arr.std().tolist()
    ]

    max_value = [
        arr.max(axis=0).tolist(),
        arr.max(axis=1).tolist(),
        arr.max().tolist()
    ]

    min_value = [
        arr.min(axis=0).tolist(),
        arr.min(axis=1).tolist(),
        arr.min().tolist()
    ]

    sum_value = [
        arr.sum(axis=0).tolist(),
        arr.sum(axis=1).tolist(),
        arr.sum().tolist()
    ]

    calculations = {
        'mean': mean,
        'variance': variance,
        'standard deviation': standard_deviation,
        'max': max_value,
        'min': min_value,
        'sum': sum_value
    }
    return calculations
print(calculate([0,1,2,3,4,5,6,7,8]))