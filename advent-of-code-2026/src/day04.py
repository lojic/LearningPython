from advent import parse

codes = parse(4)


def is_cycle(n, code):
    return all(
        len({c for i in range(offset, len(code), n) if (c := code[i]) != '?'}) < 2
        for offset in range(n)
    )


def minimum_cycle_length(code):
    return next(n for n in range(1, len(code) + 1) if is_cycle(n, code))


def solve(codes):
    return sum(minimum_cycle_length(code) for code in codes)


assert solve(codes) == 7893  # Part 1
assert solve([''.join(codes)]) == 1995  # Part 2
