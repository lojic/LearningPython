from advent import parse, re

buttons = parse(5, str.split)[0]


def press_button(val: int, button: str) -> int | None:
    button = button[1:-1]  # strip [ ]

    if m := re.fullmatch(r'(\d+)', button):  # [A]
        result = int(f'{val or ''}{m.groups()[0]}')
    elif m := re.fullmatch(r'\*(\d+)', button):  # [*A]
        result = val * int(m.groups()[0])
    elif m := re.fullmatch(r'/(\d+)', button):  # [/A]
        result = val // int(m.groups()[0])
    elif m := re.fullmatch(r'(\d+)->(\d+)', button):  # [A->B]
        result = int(str(val).replace(*m.groups()))
    elif m := re.fullmatch(r'oct', button):  # [oct]
        result = int(f'{val:o}')
    elif m := re.fullmatch(r'bksp', button):  # [bksp]
        result = int(str(val)[:-1] or '0')

    return result if result <= 9999 else None


def dfs(explored, limit=None):
    stack = [(0, 0)]  # (value, depth)

    while stack:
        current, depth = stack.pop()

        for child in [press_button(current, button) for button in buttons]:
            if child is None or (limit is None and child in explored):
                continue

            explored.add(child)

            if not (limit and depth + 1 >= limit):
                stack.append((child, depth + 1))

    return explored


assert sum(dfs({0}, 3)) == 17676  # Part 1
assert sum(dfs({0})) == 40180768  # Part 2
