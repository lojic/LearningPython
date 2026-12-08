"""Part 1 Only"""

from advent import atoms, parse

instructions = {line[0]: line for line in parse(7, atoms)}


def get_location(key):
    match instructions[key]:
        case (key, 'is', 'at', x, y):
            return (x, y)
        case (key, 'is', dx, dy, 'from', other):
            x, y = get_location(other)
            return (x + dx, y + dy)
        case (key, 'is', 'between', left, 'and', right):
            lx, ly = get_location(left)
            rx, ry = get_location(right)
            return ((lx + rx) // 2, (ly + ry) // 2)


assert get_location('SHOVEL') == (18360, 14915)  # Part 1
