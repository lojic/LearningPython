from advent import combinations, grid_to_dict, parse

map = grid_to_dict(parse(3), lambda c: c == '#')


def has_square(src, dst, aligned):
    delta = dst - src

    if not (delta.real == 0 if aligned else delta.real > 0):
        return False

    flipped = complex(delta.imag, -delta.real)
    return (src + flipped) in map and (dst + flipped) in map


def solve(aligned=True):
    return sum(
        1 for src, dst in combinations(map.keys(), 2) if has_square(src, dst, aligned)
    )


assert solve() == 329
assert solve(aligned=False) == 1622
