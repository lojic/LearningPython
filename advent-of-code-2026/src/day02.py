from advent import Counter, pairwise, parse

program = parse(2, list)[0]
points = "roygbv"
pos = {c: i for i, c in enumerate(points)}
start = 'r'


def distance(src, dst):
    return (pos[dst] - pos[src]) % len(points) or len(points)


def part1(program=program, distance=distance):
    return sum([distance(src, dst) for src, dst in pairwise([start] + program)])


def part2():
    counts = Counter(program)
    max_prog = [c for c in [start] + list(reversed(points[1:])) if counts[c]]

    def dist(src, dst):
        return distance(src, dst) + distance(dst, dst) * (counts[dst] - 1)

    return part1(max_prog, dist)


assert part1() == 3969
assert part2() == 6463
