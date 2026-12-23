from collections import Counter
from functools import reduce
from operator import mul


def part1(ids: list[int]) -> str:
    c = Counter(ids)
    top_ids = (_id for _id, _ in c.most_common(3))
    return str(reduce(mul, top_ids))


def part2(ids: list[int]) -> str:
    c = Counter(ids)
    top_ids = (_id for _id, _ in c.most_common()[:-4:-1])
    return str(reduce(mul, top_ids))


def task1(part: int, contents: str) -> str:
    ids = [int(_id) for _id in contents.split()]
    if part == 1:
        return part1(ids)
    if part == 2:
        return part2(ids)
    else:
        raise RuntimeError(f"Invalid part: {part}")
