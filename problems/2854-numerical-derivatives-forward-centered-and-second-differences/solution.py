import math


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    if dx<=0:
        raise ValueError('ValueError')

    if method == "centered":
        return (f(x + dx) - f(x - dx)) / (2 * dx)
    elif method == 'forward':
        return (f(x + dx) - f(x)) / dx
    else:
        raise ValueError('ValueError')
    
    

def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""
    if dx<=0:
        raise ValueError('ValueError')

    if method == "centered":
        return (f(x+dx) - 2 * f(x)+f(x-dx)) / (dx**2)
    elif method == 'forward':
        return (f(x+2*dx) - 2 * f(x+dx) + f(x)) / (dx**2)
    else:
        raise ValueError('ValueError')


def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""
    if derivative == 1:
        est_1 = first_derivative(f, x, dx, method=method)
        est_2 = first_derivative(f, x, dx/2, method=method)
    elif derivative == 2:
        est_1 = second_derivative(f, x, dx, method=method)
        est_2 = second_derivative(f, x, dx/2, method=method)
    else:
        raise ValueError('Error')

    error_1 = abs(est_1 - exact)
    error_2 = abs(est_2 - exact)

    
    if error_1 < 10**(-9) or error_2 < 10**(-9):
        return None

    return round(math.log2(error_1/ error_2), 2)