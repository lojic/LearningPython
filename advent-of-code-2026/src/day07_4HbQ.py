"""
Solution from 4HbQ on reddit
https://www.reddit.com/r/adventofcode/comments/1yeuk5m/comment/19tr04e2qgghs/
"""

C, P, Z = lambda s: complex(*eval(s)), {}, 'ZZZZZ'


for line in [*open('src/day07.txt'), 'SHOVEL', 'X']:
    match line.split():
        case a, _, _, c:
            E = {a: 1, Z: C(c)}  # at
        case a, _, c, _, b:
            E = {a: 1, b: -1, Z: C(c)}  # from
        case a, _, _, b, _, c:
            E = {a: 2, b: -1, c: -1}  # between
        case a,:
            E = {a: -1}

    while (p := min(E, default=Z)) < Z:
        F = P.setdefault(p, E)
        E = {
            q: v
            for q in E | F
            if q != p and (v := E.get(q, 0) - F.get(q, 0) * E[p] / F[p])
        }

    if line in ('SHOVEL', 'X'):
        print(E[Z].real, E[Z].imag)
