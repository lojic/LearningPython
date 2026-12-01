from advent import atom, Counter, parse, prod

ordered_ids = [id for id, _ in Counter(parse(1, atom)).most_common()]

assert prod(ordered_ids[:3]) == 43117448  # Part 1
assert prod(ordered_ids[-3:]) == 9623400  # Part 2
