"""Numerical check of Proposition 6. Run with Python 3, numpy and scipy."""
import csv
import random
import numpy as np
from scipy.optimize import root

A = np.diag([1., -1., -1.])
p = np.array([0., 0., 1.])


def matrix(s, angle):
    z = np.exp(1j * angle)
    c, t = np.cos(s), np.sin(s)
    return np.array([[0, -c/z, t/z], [1, 0, 0], [0, z*t, z*c]])


def transport(m, B):
    vector = p
    for letter in reversed('ba' + m):
        vector = (A if letter == 'a' else B) @ vector
    return vector


def find_zero(m, rng):
    if (1 + m.count('b')) % 3:
        return np.pi/2, 0.
    def residual(x):
        f = transport(m, matrix(*x))[2]
        return [f.real, f.imag]
    for _ in range(150):
        guess = [rng.uniform(.15, 1.52), rng.uniform(-np.pi, np.pi)]
        s, angle = root(residual, guess, tol=1e-12).x
        angle = np.angle(np.exp(1j*angle))
        if 0 < s < np.pi/2 and np.linalg.norm(residual([s, angle])) < 1e-12:
            return s, angle
    raise RuntimeError(m)


def output(word, B, psi):
    # Apply inverse letter transitions left to right to the actual input.
    for letter in word:
        psi = (A if letter == 'a' else B.conj().T) @ psi
    return psi


def check(m, rng):
    s, angle = find_zero(m, rng)
    B = matrix(s, angle)
    v = transport(m, B)
    q = np.array([-v[1].conjugate(), v[0].conjugate(), 0])
    psi = (p + q/np.linalg.norm(q)) / np.sqrt(2)
    left = output('ab'+m+'ba', B, psi)
    right = output('ba'+m+'ab', B, psi)
    overlap = abs(np.vdot(left, right))
    error = max(abs(np.linalg.norm(x)-1) for x in (psi,left,right))
    if not (abs(v[2]) < 1e-12 and overlap < 1e-12 and error < 1e-12):
        raise ArithmeticError(m)
    return m, 1+m.count('b'), s, angle, abs(v[2]), overlap, error


def main():
    rng = random.Random(20261214)
    words = ['', 'bb', 'babaabbaba', 'baabababba', 'abbababaab', 'ababbaabab']
    while len(words) < 606:
        m = ''.join(rng.choices('ab', k=rng.randint(8, 100)))
        if m not in words:
            words.append(m)
    rows = [check(m, rng) for m in words]
    with open('witnesses.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['middle','d','s','arg_z','abs_f','abs_overlap','max_norm_error'])
        writer.writerows(rows)
    for sample in [rows[6:],rows]:
        print(len(sample), 'words,', sum(row[1]%3==0 for row in sample), 'interior zeros')
        print('Max abs_f, abs_overlap, norm error:', np.max([r[4:] for r in sample],axis=0))


if __name__ == '__main__':
    main()
