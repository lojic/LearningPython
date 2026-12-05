from advent import parse, re, setrecursionlimit

setrecursionlimit(5000)
buttons = parse(5, str.split)[0]


def press_button(val: int, button: str) -> str | None:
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


def search(val, result, max_depth=None, depth=0):
    if depth > max_depth if max_depth else val in result:
        return result

    result.add(val)

    for button in buttons:
        if next_val := press_button(val, button):
            search(next_val, result, max_depth, depth + 1)

    return result


assert sum(search(0, set(), 3)) == 17676  # Part 1
assert sum(search(0, set())) == 40180768  # Part 2
