"""With assistance. I spent a lot of time coding up an incorrect
ad-hoc program. Then I looked for help and learned this was just a system
of linear equations if you look at it properly :)"""

from advent import atoms, parse, np

variables, equations, b = {}, [], []

for row, line in enumerate(parse(7, atoms)):
    match line:
        case (key, 'is', 'at', x, y):
            terms, rhs = [(key, 1)], complex(x, y)
        case (key, 'is', dx, dy, 'from', other):
            terms, rhs = [(key, 1), (other, -1)], complex(dx, dy)
        case (key, 'is', 'between', left, 'and', right):
            terms, rhs = [(key, 2), (left, -1), (right, -1)], 0

    equations += [(row, variables.setdefault(k, len(variables)), v) for k, v in terms]
    b.append(rhs)

A = np.zeros((len(b), len(variables)))

for row, col, coeff in equations:
    A[row, col] = coeff

solution = np.linalg.lstsq(A, b)[0]  # Least squares matrix solution

for key, answer in [('SHOVEL', (18360, 14915)), ('X', (16807, 12500))]:
    z = solution[variables[key]]
    assert (round(z.real), round(z.imag)) == answer
