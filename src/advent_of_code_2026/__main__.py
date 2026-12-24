import pathlib

import click
from loguru import logger

from .task1 import task1
from .task2 import task2
from .task3 import task3

REPO_ROOT = pathlib.Path(__file__) / ".." / ".." / ".."


@click.command()
@click.argument("day", type=click.IntRange(1, 25))
@click.argument("part", type=click.IntRange(1, 2))
@click.argument("filename", type=str)
def cli(day: int, part: int, filename: str):
    path = (REPO_ROOT / "inputs" / filename).resolve()
    logger.info(
        "Running day {}, part {}, file {}, file size {} bytes",
        day,
        part,
        filename,
        path.stat().st_size,
    )
    contents = path.read_text().strip()
    match day:
        case 1:
            print(task1(part, contents))
        case 2:
            print(task2(part, contents))
        case 3:
            print(task3(part, contents))
        case _:
            raise RuntimeError(f"Invalid day: {day}")


def main():
    cli()
