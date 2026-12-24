from collections.abc import Iterable
from enum import StrEnum
from itertools import product
from typing import Self

from loguru import logger


class Tile(StrEnum):
    TREE = "#"
    GROUND = "."


class Forest:
    def __init__(
        self, tiles: list[list[Tile]], tree_coords: tuple[tuple[int, int], ...]
    ):
        self.tiles = tiles
        self.tree_coords = tree_coords

    def at(self, x: int, y: int) -> Tile:
        return self.tiles[y][x]

    def contains(self, x: int, y: int) -> bool:
        return 0 <= x < len(self.tiles[0]) and 0 <= y < len(self.tiles)

    def argtiles(self) -> Iterable[tuple[int, int]]:
        return product(range(len(self.tiles[0])), range(len(self.tiles)))

    def argtrees(self) -> Iterable[tuple[int, int]]:
        return self.tree_coords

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
        return cls(
            tiles=[[Tile(raw_tile) for raw_tile in row] for row in raw_rows],
            tree_coords=tuple(
                (x, y)
                for x in range(len(raw_rows[0]))
                for y in range(len(raw_rows))
                if raw_rows[y][x] == Tile.TREE.value
            ),
        )

    def render_points(self, tiles: Iterable[tuple[int, int]]) -> str:
        filled_tiles = set(tiles)
        return "\n".join(
            "".join(
                "." if (x, y) not in filled_tiles else "#"
                for x in range(len(self.tiles[0]))
            )
            for y in range(len(self.tiles))
        )


def part1(forest: Forest) -> str:
    square_count = 0
    for side_size in range(1, forest.min_dimension + 1):
        for pivot_x in range((forest.x_dimension - side_size - 1) + 1):
            for pivot_y in range((forest.y_dimension - side_size - 1) + 1):
                tiles_to_check = (
                    (pivot_x, pivot_y),
                    (pivot_x + side_size, pivot_y),
                    (pivot_x, pivot_y + side_size),
                    (pivot_x + side_size, pivot_y + side_size),
                )
                if all(
                    forest.at(tile_at[0], tile_at[1]) == Tile.TREE
                    for tile_at in tiles_to_check
                ):
                    square_count += 1
    return str(square_count)


def part2(forest: Forest):
    square_count = 0
    for p1 in forest.argtrees():
        for p2 in forest.argtrees():
            good_side = (p1 != p2) and (p2[0] >= p1[0]) and (p2[1] > p1[1])
            if not good_side:
                continue

            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]

            p3 = (p1[0] + dy, p1[1] - dx)
            p4 = (p2[0] + dy, p2[1] - dx)
            if not forest.contains(*p3) or not forest.contains(*p4):
                continue

            if all(
                forest.at(tile_at[0], tile_at[1]) == Tile.TREE
                for tile_at in (p1, p2, p3, p4)
            ):
                logger.info("Square: {} {} {} {}", p1, p2, p3, p4)
                square_count += 1
    return str(square_count)


def task3(part: int, contents: str) -> str:
    forest = Forest.from_str(contents)
    if part == 1:
        return part1(forest)
    if part == 2:
        return part2(forest)
    else:
        raise RuntimeError(f"Invalid {part=}")
