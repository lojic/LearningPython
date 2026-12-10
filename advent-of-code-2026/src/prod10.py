from advent import CARDINAL_DIRS, deque, grid_neighbors, grid_to_dict, parse, prod

regions = [grid_to_dict(tuple(region.split())) for region in parse(10, sep='\n\n')]


def min_instructions(region, robot):
    seen = {robot}
    q = deque([(robot, 0)])  # position, depth

    while q:
        pos, depth = q.popleft()
        depth += 1

        for neighbor in grid_neighbors(region, pos, CARDINAL_DIRS):
            c = region[neighbor]
            if c == 'S':
                return depth
            elif c == '.' and neighbor not in seen:
                seen.add(neighbor)
                q.append((neighbor, depth))


def part1():
    return prod(
        sum(
            min_instructions(region, robot)
            for robot in [pos for pos in region if region[pos] == '@']
        )
        for region in regions
    )


assert part1() == 37430231040
