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
    """Breadth First Search"""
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


def total_cost(robots, shelters, depth):
    """
    Cost, g(n) is depth
    Heuristic, h(n) is Manhattan Distance
    Total cost, f(n) = g(n) + h(n)
    """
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
    """
    A* Search
    Cost function, g(n), is depth
    Heuristic function, h(n), is Manhattan Distance
    Total cost, f(n) = g(n) + h(n)

    There are some interesting aspects for this Part 2. Since we're searching multiple robots
    concurrently, I compute f(n) = g(n) + h(n) for each robot, and then use the sum of individual
    robot total costs for the overall total cost value to be used in the priority queue.

    In an earlier version, I just summed the heuristic (Manhattan Distance) for the robots, and
    then added a single depth. This is *much* worse :)
    """
    robots = tuple(ordered_chars(region, '@'))
    shelters = tuple(ordered_chars(region, 'S'))
    seq = count_from()
    seen = {robots}
    # Priority queue using heappush() and heappop()
    q = [(total_cost(robots, shelters, 0), 0, next(seq), robots)]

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
                heappush(q, (total_cost(t, shelters, depth), depth, next(seq), t))


def part2():
    return prod(broadcast_instructions(region) for region in regions)


assert part1() == 37430231040
assert part2() == 765478350
