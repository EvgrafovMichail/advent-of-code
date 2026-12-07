from collections.abc import Callable
from pathlib import Path

from numpy import linalg as la


def read_graph(path_to_file: Path) -> dict[int, list[int]]:
    adj_matrix = dict[int, list[int]]()
    
    with path_to_file.open(mode="r") as file:
        for line in file:
            vertex_str, vertexes_adj_str = line.strip().split("-")
            vertex = int(vertex_str)
            vertexes_adj = [int(v) for v in vertexes_adj_str.split(",")]
            adj_matrix.setdefault(vertex, []).extend(vertexes_adj)

            for v in vertexes_adj:
                adj_matrix.setdefault(v, []).append(vertex)

    return adj_matrix


def get_distances(
    vertex_start: int,
    graph: dict[int, list[int]],
) -> dict[int, int]:
    vertex_to_dist = dict[int, int]()
    queue = [(vertex_start, 0)]

    while queue:
        vertex_curr, dist_curr = queue.pop(0)

        if vertex_curr in vertex_to_dist:
            continue

        vertex_to_dist[vertex_curr] = dist_curr

        for vertex_adj in graph[vertex_curr]:
            queue.append((vertex_adj, dist_curr + 1))

    return vertex_to_dist


def get_part1_result(graph: dict[int, list[int]]) -> int:
    vertex_to_dist_max = dict[int, int]()

    for vertex, vertexes_adj in graph.items():
        if len(vertexes_adj) < 4:
            continue

        vertex_to_dist = get_distances(
            vertex_start=vertex,
            graph=graph,
        )
        vertex_to_dist_max[vertex] = max(vertex_to_dist.values())

    return min(vertex_to_dist_max, key=lambda v: vertex_to_dist_max[v])


def get_abscissa_axis(
    graph: dict[int, list[int]],
    vertex_center: int,
) -> tuple[int, int, int]:
    vertex_to_dist = get_distances(
        vertex_start=vertex_center,
        graph=graph,
    )
    dist_max = max(vertex_to_dist.values())
    vertexes_angle = [
        vertex for vertex, dist in vertex_to_dist.items()
        if dist == dist_max
    ]
    vertex_first = vertexes_angle[0]
    vertex_to_dist = get_distances(
        vertex_start=vertex_first,
        graph=graph,
    )
    vertex_second = min(
        vertexes_angle[1:],
        key=lambda v: vertex_to_dist[v],
    )

    return vertex_first, vertex_second, dist_max // 2 + 1


def get_vertexes_coodinates(
    abscissa_axis: tuple[int, int],
    vertexes: list[int],
    graph: dict[int, list[int]],
) -> list[tuple[int, int]]:
    v1, v2, grid_size = abscissa_axis
    coordinates = list[tuple[int, int]]()
    
    for vertex in vertexes:
        vertex_to_dist = get_distances(
            vertex_start=vertex,
            graph=graph,
        )
        dist1 = vertex_to_dist[v1]
        dist2 = vertex_to_dist[v2]
        abscissa = (grid_size + dist1 - dist2) // 2
        coordinates.append((abscissa, dist1 - abscissa))

    return coordinates


def make_transform(
    old: list[tuple[int, int]],
    new: list[tuple[int, int]],
) -> Callable[[tuple[int, int]], tuple[int, int]]:
    matrix = [[x, y, 1] for x, y in old]
    a, b, e = la.solve(matrix, [u for u, _ in new])
    c, d, f = la.solve(matrix, [v for _, v in new])

    def transform(point: tuple[int, int]) -> tuple[int, int]:
        x, y = point
        return int(a * x + b * y + e), int(c * x + d * y + f)

    return transform


def get_part2_result(
    vertex_center: int,
    graph: dict[int, list[int]],
    coordinates_new: dict[int, tuple[int, int]],
    vertex_target: tuple[int, int],
) -> tuple[int, int]:
    abscissa_axis = get_abscissa_axis(
        vertex_center=vertex_center,
        graph=graph,
    )
    coordinates_old = get_vertexes_coodinates(
        abscissa_axis=abscissa_axis,
        vertexes=[*coordinates_new, vertex_target],
        graph=graph,
    )
    transform = make_transform(
        old=coordinates_old[:-1],
        new=list(coordinates_new.values()),
    )

    return transform(coordinates_old[-1])


if __name__ == "__main__":
    graph = read_graph(Path("./input.txt"))
    vertex_center = get_part1_result(graph)
    print(f"part1 result: {vertex_center}")

    x, y = get_part2_result(
        vertex_center=vertex_center,
        graph=graph,
        coordinates_new={
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        },
        vertex_target=2026,
    )
    print(f"part2 result: {x},{y}")
