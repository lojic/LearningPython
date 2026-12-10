from advent import (
    CARDINAL_DIRS,
    count_from,
    deque,
    heappop,
    heappush,
    grid_neighbors,
    grid_to_dict,
    parse,
    prod,
)

regions = [grid_to_dict(tuple(region.split())) for region in parse(10, sep='\n\n')]


def ordered_chars(region, c):
    """Sort the positions of specified character from left to right"""
    return sorted([pos for pos in region if region[pos] == c], key=lambda pos: pos.real)


# Part 1 -----------------------------------------------------------------------


def min_instructions(region, robot):
    seen = {robot}
    q = deque([(robot, 0)])  # position, depth

    while q:
        pos, depth = q.popleft()
        depth += 1

        for neighbor in grid_neighbors(region, pos, CARDINAL_DIRS):
            c = region[neighbor]

            if c == 'S':
                return depth  # Success !
            elif c == '.' and neighbor not in seen:
                seen.add(neighbor)
                q.append((neighbor, depth))


def part1():
    return prod(
        sum(min_instructions(region, robot) for robot in ordered_chars(region, '@'))
        for region in regions
    )


# Part 2 -----------------------------------------------------------------------


def heuristic(robots, shelters, depth):
    """Sum of Manhattan Distance and depth for each robot"""
    return sum(
        abs(robots[i].real - shelters[i].real)
        + abs(robots[i].imag - shelters[i].imag)
        + depth
        for i in range(len(robots))
    )


def move(region, pos, delta):
    """Return the next position of the robot if it can move; otherwise the same position"""
    next_pos = pos + delta
    return next_pos if region.get(next_pos) in ['.', 'S', '@'] else pos


def broadcast_instructions(region):
    robots = tuple(ordered_chars(region, '@'))
    shelters = tuple(ordered_chars(region, 'S'))
    seq = count_from()
    seen = {robots}
    q = [(heuristic(robots, shelters, 0), 0, next(seq), robots)]

    while q:
        _, depth, _, robots = heappop(q)
        depth += 1

        for delta in CARDINAL_DIRS:
            t = tuple((move(region, pos, delta) for pos in robots))

            if all(region.get(pos) == 'S' for pos in t):
                # Success!
                return depth

            if t != robots and t not in seen:
                seen.add(t)
                heappush(q, (heuristic(t, shelters, depth), depth, next(seq), t))


def part2():
    return prod(broadcast_instructions(region) for region in regions)


assert part1() == 37430231040
assert part2() == 765478350
