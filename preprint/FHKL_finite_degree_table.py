"""Illustrative numerical comparison for FHKL manuscript v0.6.

Harris's first-derivative values: Table I of L. A. Harris (1998),
https://www.ms.uky.edu/~larry/paper.dir/tableI.pdf (even degrees).
Computed maxima are estimates, not interval-certified.
"""
import numpy as np
from scipy.optimize import minimize_scalar

HARRIS = {2: 4.0, 4: 10.392305, 8: 25.358580,
          12: 41.914185, 16: 59.485946, 20: 77.807218}


def row(d, harris):
    j = np.arange(1, d + 1)
    roots = np.exp(2j * np.pi * j / (2 * d + 1))
    def p(x):
        return np.prod((np.asarray(x)[..., None] - roots) / (1 - roots), axis=-1).imag
    grid = np.linspace(-1, 1, 40001)
    values = abs(p(grid))
    peaks = np.where((values[1:-1] >= values[:-2]) &
                     (values[1:-1] >= values[2:]))[0] + 1
    candidates = [values[0], values[-1]]
    for i in peaks:
        opt = minimize_scalar(lambda x: -abs(p(x)),
                              bounds=(grid[i-1], grid[i+1]), method='bounded',
                              options={'xatol': 1e-14})
        candidates.append(-opt.fun)
    norm = max(candidates)
    doubled = np.sum(1 / np.tan(np.pi * j / (2*d+1)))
    return d, norm, doubled, doubled / norm, harris


if __name__ == '__main__':
    print('d,A_d,2P_prime,normalized_M_lower_estimate,Harris_M')
    for d, harris in HARRIS.items():
        r = row(d, harris)
        print(f'{r[0]},' + ','.join(f'{x:.6f}' for x in r[1:]))
