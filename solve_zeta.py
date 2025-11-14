from scipy.optimize import fsolve
import numpy as np

def func(zeta, T, r):
    return T**2 - ((1 + 4*r**2*zeta**2) / ((1-r**2)**2 + 4*r**2*zeta**2))

T = 0.25
r = 0.993
root = fsolve(func, 0.5, args=(T, r))
print(root)
