COLORS = "roygbv"
START_COLOR = COLORS[0]


def _build_distance_map():
    colors = COLORS * 2
    m = {}
    for idx, waypoint in enumerate(COLORS):
        for dest in COLORS:
            distance = colors[idx + 1 :].index(dest) + 1
            m.setdefault(waypoint, {})[dest] = distance
    return m


DISTANCE_MAP: dict[str, dict[str, int]] = _build_distance_map()


def part1(program: str) -> str:
    cur = START_COLOR
    total_dist = 0
    for next_waypoint in program:
        total_dist += DISTANCE_MAP[cur][next_waypoint]
        cur = next_waypoint
    return str(total_dist)


def part2(program: str) -> str:
    return str(
        (len(program) - len(COLORS) + 1) * len(COLORS)
        + (len(COLORS) - 1) * (len(COLORS) - 1)
    )


def task2(part: int, contents: str) -> str:
    if part == 1:
        return part1(contents)
    if part == 2:
        return part2(contents)
    else:
        raise RuntimeError(f"Invalid {part=}")
