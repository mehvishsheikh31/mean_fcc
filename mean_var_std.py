import numpy as np

def calculate(list_no):
    
    if len(list_no) != 9:
        raise ValueError("List must contain nine numbers.")

    
    new = np.array(list_no).reshape(3, 3)

   
    cmean = np.mean(new, axis=0).tolist()
    rmean = np.mean(new, axis=1).tolist()
    mean = np.mean(new)

    cvar = np.var(new, axis=0).tolist()
    rvar = np.var(new, axis=1).tolist()
    var = np.var(new)

    cstd = np.std(new, axis=0).tolist()
    rstd = np.std(new, axis=1).tolist()
    std = np.std(new)

    cmax = np.max(new, axis=0).tolist()
    rmax = np.max(new, axis=1).tolist()
    max_val = np.max(new)

    cmin = np.min(new, axis=0).tolist()
    rmin = np.min(new, axis=1).tolist()
    min_val = np.min(new)

    csum = np.sum(new, axis=0).tolist()
    rsum = np.sum(new, axis=1).tolist()
    sum_val = np.sum(new)

    calculations = {
        'mean': [cmean, rmean, mean],
        'variance': [cvar, rvar, var],
        'standard deviation': [cstd, rstd, std],
        'max': [cmax, rmax, max_val],
        'min': [cmin, rmin, min_val],
        'sum': [csum, rsum, sum_val]
    }

    return calculations
