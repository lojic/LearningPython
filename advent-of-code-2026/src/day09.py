from advent import CARDINAL_DIRS, deque, grid_neighbors, grid_to_dict, parse

lines = parse(9)
width = len(lines[0])
height = len(lines)
G = grid_to_dict(lines)
q = deque()

# | F - 7 L J
traces = {
    '|': {
        -1j: {'|', 'F', '7', '.'},
        1: {None, '#', '|', 'F', 'L', '.'},
        1j: {'|', 'L', 'J', '.'},
        -1: {None, '#', '|', '7', 'J', '.'},
    },
    '-': {
        -1j: {None, '#', '-', 'L', 'J', '.'},
        1: {'-', '7', 'J', '.'},
        1j: {None, '#', '-', 'F', '7', '.'},
        -1: {'-', 'F', 'L', '.'},
    },
    'F': {
        -1j: {None, '#', '-', 'L', 'J', '.'},
        1: {'-', '7', 'J', '.'},
        1j: {'|', 'L', 'J', '.'},
        -1: {None, '#', '|', '7', 'J', '.'},
    },
    '7': {
        -1j: {None, '#', '-', 'L', 'J', '.'},
        1: {None, '#', '|', 'F', 'L', '.'},
        1j: {'|', 'L', 'J', '.'},
        -1: {'-', 'F', 'L', '.'},
    },
    'L': {
        -1j: {'|', 'F', '7', '.'},
        1: {'-', '7', 'J', '.'},
        1j: {None, '#', '-', 'F', '7', '.'},
        -1: {None, '#', '|', '7', 'J', '.'},
    },
    'J': {
        -1j: {'|', 'F', '7', '.'},
        1: {None, '#', '|', 'F', 'L', '.'},
        1j: {None, '#', '-', 'F', '7', '.'},
        -1: {'-', 'F', 'L', '.'},
    },
}

base_times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}


def print_grid():
    for y in range(height):
        for x in range(width):
            print(G[complex(x, y)], end='')
        print('')
    print('')


def valid(pos, trace):
    for k, v in traces[trace].items():
        if G.get(pos + k) not in v:
            return False

    return True


def resolved_trace(pos):
    candidates = [trace for trace in traces if valid(pos, trace)]

    if len(candidates) == 1:
        return candidates[0]


def evaluate(pos):
    if c := resolved_trace(pos):
        G[pos] = c
        for neighbor in grid_neighbors(G, pos, CARDINAL_DIRS):
            if G[neighbor] == '.':
                q.append(neighbor)


# Push all damaged trace positions onto queue
for y in range(height):
    for x in range(width):
        pos = complex(x, y)
        if G[pos] == '.':
            q.append(complex(x, y))

# Resolve as many damaged traces as possible
while q:
    pos = q.popleft()
    evaluate(pos)


def part1():
    return sum(
        base_times.get(val, 0) * (1 + pos.imag + 1000 * pos.real)
        for pos, val in G.items()
    )


assert part1() == 7925609561
