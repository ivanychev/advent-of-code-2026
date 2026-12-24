from collections.abc import Iterable
from enum import StrEnum
from itertools import product
from typing import Self

from loguru import logger


class Tile(StrEnum):
    TREE = "#"
    GROUND = "."


class Tree:
    def __init__(self, tiles: list[list[Tile]]):
        self.tiles = tiles

    def at(self, x: int, y: int) -> Tile:
        return self.tiles[y][x]

    def contains(self, x: int, y: int) -> bool:
        return 0 <= x < len(self.tiles[0]) and 0 <= y < len(self.tiles)

    def argtiles(self) -> Iterable[tuple[int, int]]:
        return product(range(len(self.tiles[0])), range(len(self.tiles)))

    @property
    def min_dimension(self) -> int:
        return min(len(self.tiles), len(self.tiles[0]))

    @property
    def x_dimension(self) -> int:
        return len(self.tiles[0])

    @property
    def y_dimension(self) -> int:
        return len(self.tiles)

    @classmethod
    def from_str(cls, raw: str) -> Self:
        raw_rows = raw.split("\n")
        return cls([[Tile(raw_tile) for raw_tile in row] for row in raw_rows])

    def render_points(self, tiles: Iterable[tuple[int, int]]) -> str:
        filled_tiles = set(tiles)
        return "\n".join(
            "".join(
                "." if (x, y) not in filled_tiles else "#"
                for x in range(len(self.tiles[0]))
            )
            for y in range(len(self.tiles))
        )


def part1(tree: Tree) -> str:
    square_count = 0
    for side_size in range(1, tree.min_dimension + 1):
        for pivot_x in range((tree.x_dimension - side_size - 1) + 1):
            for pivot_y in range((tree.y_dimension - side_size - 1) + 1):
                tiles_to_check = (
                    (pivot_x, pivot_y),
                    (pivot_x + side_size, pivot_y),
                    (pivot_x, pivot_y + side_size),
                    (pivot_x + side_size, pivot_y + side_size),
                )
                if all(
                    tree.at(tile_at[0], tile_at[1]) == Tile.TREE
                    for tile_at in tiles_to_check
                ):
                    square_count += 1
    return str(square_count)


def part2(tree: Tree):
    square_count = 0
    for p1 in tree.argtiles():
        for p2 in tree.argtiles():
            good_side = (p1 != p2) and (p2[0] >= p1[0]) and (p2[1] > p1[1])
            if not good_side:
                continue

            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]

            p3 = (p1[0] + dy, p1[1] - dx)
            p4 = (p2[0] + dy, p2[1] - dx)
            if not tree.contains(*p3) or not tree.contains(*p4):
                continue

            if all(
                tree.at(tile_at[0], tile_at[1]) == Tile.TREE
                for tile_at in (p1, p2, p3, p4)
            ):
                logger.info("Square: {} {} {} {}", p1, p2, p3, p4)
                square_count += 1
    return str(square_count)


def task3(part: int, contents: str) -> str:
    tree = Tree.from_str(contents)
    if part == 1:
        return part1(tree)
    if part == 2:
        return part2(tree)
    else:
        raise RuntimeError(f"Invalid {part=}")
