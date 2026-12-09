from attrs import frozen
from collections import Counter, defaultdict, namedtuple, deque
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from functools import lru_cache, cmp_to_key, reduce, cache
from heapq import heappop, heappush
from itertools import (
    batched,
    chain,
    combinations,
    count as count_from,
    groupby,
    pairwise,
    permutations,
    product as cross_product,
)
from math import ceil, inf, isfinite, prod, remainder, gcd, floor, lcm, sqrt, dist
from pathlib import Path
from statistics import mean, median
from sys import setrecursionlimit
from typing import Any, Final
import datetime as dt
lazy import matplotlib.pyplot as plt
lazy import networkx as nx
lazy import numpy as np
import operator
import re
import timeit

__all__ = [
    # Re-exported for day scripts (from advent import *)
    "Counter",
    "defaultdict",
    "deque",
    "namedtuple",
    "cache",
    "lru_cache",
    "cmp_to_key",
    "reduce",
    "heappop",
    "heappush",
    "combinations",
    "permutations",
    "chain",
    "count_from",
    "cross_product",
    "groupby",
    "ceil",
    "floor",
    "gcd",
    "inf",
    "lcm",
    "prod",
    "remainder",
    "sqrt",
    "dist",
    "mean",
    "median",
    "dataclass",
    "field",
    "frozen",
    "setrecursionlimit",
    "dt",
    "np",
    "nx",
    "operator",
    "plt",
    "re",
    "timeit",
    "Any",
    "Callable",
    "Iterable",
    "Iterator",
    "Mapping",
    "Sequence",
    # Types
    "Point",
    "Grid",
    # Helpers
    "ALL_DIRS",
    "atom",
    "atoms",
    "binary_search",
    "bool_list_to_decimal",
    "compose",
    "decimal_to_bool_list",
    "digits",
    "file_to_lines",
    "findf",
    "grid_neighbors",
    "grid_to_dict",
    "grid_word_search",
    "ints",
    "iterate",
    "mapt",
    "non_negative_ints",
    "parse",
    "partition",
    "quantify",
    "trunc",
    "words",
]

type Point = complex
type Grid[T] = dict[Point, T]


def binary_search(predicate: Callable[[int], bool], low: int, high: int) -> int | None:
    """
    Return the minimum index, n, for which predicate(n) is True.
    Return None if not found
    """

    result = None

    while low <= high:
        mid = (low + high) // 2

        if predicate(mid):
            result = mid
            high = mid - 1
        else:
            low = mid + 1

    return result


def bool_list_to_decimal(lst: list[int]) -> int:
    """
    Convert a list of boolean integers to the decimal equivalent.
    [1, 0, 1, 1] -> 11
    """
    return int("".join([str(n) for n in lst]), 2)


def compose[T, U, V](f: Callable[[U], T], g: Callable[[V], U]) -> Callable[[V], T]:
    """
    Compose two functions
    compose(f, g)(x) == f(g(x))
    """
    return lambda x: f(g(x))


def decimal_to_bool_list(n: int) -> list[int]:
    """
    Convert a decimal number to a list of boolean numbers.
    """
    return [int(digit) for digit in bin(n)[2:]]


def file_to_lines(fname: str) -> list[str]:
    """Read a file and return a list of the lines in the file."""
    return Path(fname).read_text().splitlines()


def findf[T](pred: Callable[[T], bool], seq: Iterable[T]) -> T | None:
    """
    Return the first element of an iterable satisfying the predicate,
    or None, if none is found.
    """
    return next((x for x in seq if pred(x)), None)


ALL_DIRS: Final[tuple[Point, ...]] = (
    -1j,
    1 - 1j,
    1,
    1 + 1j,
    1j,
    -1 + 1j,
    -1,
    -1 - 1j,
)

CARDINAL_DIRS: Final[tuple[Point, ...]] = (
    -1j,  # Up
    1,  # Right
    1j,  # Down
    -1,  # Left
)


def grid_neighbors(
    grid: Mapping[Point, object], pos: Point, dirs: tuple[Point, ...] = ALL_DIRS
) -> list[Point]:
    return [neighbor for d in dirs if (neighbor := (pos + d)) in grid]


def grid_to_dict(
    lines: tuple[str, ...],
    elem_filter: Callable[[str], bool] = lambda x: True,
    elem_transform: Callable[[str], Any] = lambda x: x,
    row_filter: Callable[[str], bool] = lambda x: True,
    row_transform: Callable[[str], Any] = lambda x: x,
) -> Grid[Any]:
    """
    Grids are very common in Advent of Code puzzles. This function makes it
    easier to convert a puzzles textual input into a dict representation of
    a grid. Allowing transforms and filters of both rows and elements provides
    a lot of flexibility.

    See tests for examples of use.
    """
    return {
        complex(col, row): elem_transform(elem)
        for row, line in enumerate(lines)
        if row_filter(line)
        for col, elem in enumerate(row_transform(line))
        if elem_filter(elem)
    }


def grid_word_search(
    grid: Sequence[Sequence[str]],
    word: str,
    dirs: tuple[complex, ...] = ALL_DIRS,
    offset: int = 0,
) -> Iterator[tuple[int, int, complex]]:
    """
    Generate (x, y, direction) tuples for words in the grid. The
    dirs parameter specifies the allowable orientations, and the
    offset parameter allows shifting the word. Consider a 3-letter
    word. Using an offset of 0 would be typical and match words
    starting at (x, y). Using an offset of -1 would match words
    with the 2nd letter at (x, y).
    """
    width = len(grid[0])
    height = len(grid)
    word_list = list(word)

    def get(c: complex) -> str | None:
        x, y = int(c.real), int(c.imag)
        return grid[y][x] if 0 <= x < width and 0 <= y < height else None

    for dir in dirs:
        for x in range(width):
            for y in range(height):
                if word_list == [
                    get(complex(x, y) + (n + offset) * dir) for n in range(len(word))
                ]:
                    yield (x, y, dir)


def iterate[T](fun: Callable[[T], T], arg: T, n: int) -> T:
    """Return the result of repeatedly applying fun to arg n times."""
    for _ in range(n):
        arg = fun(arg)

    return arg


def partition[T](
    seq: Iterable[T], pred: Callable[[T], bool]
) -> tuple[list[T], list[T]]:
    """
    Similar to filter, except a 2-tuple is returned: the items for which
    pred returns True, and the items for which pred returns False.
    """
    yes: list[T] = []
    no: list[T] = []

    for item in seq:
        (yes if pred(item) else no).append(item)

    return yes, no


# Code from Peter Norvig's Advent of Code utilities


def atom(text: str) -> float | int | str:
    """Parse text into a single float or int or str."""
    try:
        return int(text)
    except ValueError:
        pass

    try:
        x = float(text)

        if not isfinite(x):
            return text  # e.g. "inf" "nan"

        return int(x) if x.is_integer() else x
    except ValueError:
        return text


def atoms(text: str) -> tuple[float | int | str, ...]:
    """A tuple of all the atoms (numbers or symbol names) in text."""
    return mapt(atom, re.findall(r'[-+*.a-zA-Z_0-9]+', text))


def digits(text: str) -> tuple[int, ...]:
    """A tuple of all the digits in text (as ints 0-9), ignoring non-digit characters."""
    return mapt(int, re.findall(r'[0-9]', text))


def ints(text: str) -> tuple[int, ...]:
    """A tuple of all the integers in text, ignoring non-number characters."""
    return mapt(int, re.findall(r'-?[0-9]+', text))


def mapt[T, R](fn: Callable[[T], R], items: Iterable[T]) -> tuple[R, ...]:
    """map(fn, *args) and return the result as a tuple."""
    return tuple(map(fn, items))


def non_negative_ints(text: str) -> tuple[int, ...]:
    """A tuple of all the digit runs in text as non-negative ints. A '-' is
    treated as a separator, not a sign: positive_ints("1-3") == (1, 3).
    Use ints() when the input contains real negative numbers."""
    return mapt(int, re.findall(r'[0-9]+', text))


def parse[T = str](
    day: int,
    parser: Callable[[str], T] = str,
    sep: str = '\n',
    print_lines: int | None = None,
    root: str | Path = Path(__file__).parent,
    do_rstrip: bool = True,
) -> tuple[T, ...]:
    """
    Split the day's input file into entries separated by
    `sep`, and apply `parser` to each.
    """
    path = Path(root) / f'day{day:02}.txt'
    text = path.read_text(encoding='utf-8')

    if do_rstrip:
        text = text.rstrip()

    entries = mapt(parser, text.split(sep))

    if print_lines:
        all_lines = text.splitlines()
        lines = all_lines[:print_lines]
        head = f'{path} ➜ {len(text)} chars, {len(all_lines)} lines; first {len(lines)} lines:'
        dash = "-" * 100

        print(f'{dash}\n{head}\n{dash}')

        for line in lines:
            print(trunc(line))

        print(
            f'{dash}\nparse({day}) ➜ {len(entries)} entries:\n'
            f'{dash}\n{trunc(str(entries))}\n{dash}'
        )

    return entries


def quantify[T](iterable: Iterable[T], pred: Callable[[T], bool] = bool) -> int:
    """Count the number of items in iterable for which pred is true."""
    return sum(1 for item in iterable if pred(item))


def trunc(s: str, left: int = 70, right: int = 25, dots: str = ' ... ') -> str:
    """All of string s if it fits; else left and right ends of s with dots in the middle."""
    return s if len(s) <= left + right + len(dots) else s[:left] + dots + s[-right:]


def words(text: str) -> tuple[str]:
    """A list of all the alphabetic words in text, ignoring non-letters."""
    return tuple(re.findall(r'[a-zA-Z]+', text))
