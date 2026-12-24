"""Independent finite tests for the short-time law and the gap argument."""

from math import comb, pi
import numpy as np


def pair_test(c, count):
    # N=L=2. On [0,1] the relative wave has Robin and Neumann ends.
    # Write k=n*pi+phase and solve k*tan(phase)=c/2.
    start = np.arange(count, dtype=float)*pi
    lo = np.zeros(count)
    hi = np.full(count, pi/2)
    for _ in range(52):
        phase = (lo+hi)/2
        mask = (start+phase)*np.tan(phase) < c/2
        lo = np.where(mask, phase, lo)
        hi = np.where(mask, hi, phase)
    k = start + (lo+hi)/2
    coeff = 4*c/(4*k*k+c*c+2*c)
    # Positive weights of the boundary trace, with an elementary tail bound.
    tail = c/(pi*pi*(count-1))
    if not abs(1-coeff.sum()) < tail:
        raise ArithmeticError("initial contact")
    return k, coeff, tail


def crossover(lam):
    # Integrate the displayed U(1) over 0 <= y <= 10.
    x, w = np.polynomial.legendre.leggauss(160)
    y = 5*(x+1)
    return 10/np.sqrt(pi)*np.sum(w*np.exp(-y*y-(1+1j)*lam*y))


def contacts():
    for c in [4, 64, 1024]:
        k, coeff, tail = pair_test(c, 2**18)
        for lam in [0.125, 0.5, 1, 2]:
            t = (lam/c)**2
            amplitude = np.sum(coeff*np.exp(-2j*t*k*k))
            print(f"{c:4d} {lam:6.3f} {abs(amplitude)**2:.8f} "
                  f"{abs(crossover(lam))**2:.8f} {2*tail:.3g}")


def derivative_counts():
    count = 0
    for m in range(3, 81):
        for k in range(1, m):
            j = m-k
            for a in range(3, 2*m-2, 2):
                b = 2*m-a
                same = sum(comb(n, 2*d) for n in (a, b) for d in (k, j))
                if same >= comb(2*m, 2*k):
                    raise ArithmeticError((m, k, a, b))
                count += 1
    print(f"Strict subset inequalities checked: {count}")


if __name__ == "__main__":
    print(" c    lambda    g/a        |U(1)|^2   series tail bound")
    contacts()
    derivative_counts()
