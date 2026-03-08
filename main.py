from __future__ import annotations

import argparse
from math import sqrt
from pathlib import Path

SQUARE_SIZE = 10
SQUARE_DIAGONAL = SQUARE_SIZE * sqrt(2)
HALF_DIAGONAL = SQUARE_DIAGONAL / 2

BACKGROUND_COLOR = "#F2E7D2"
BASE_COLOR = "#1E1713"
EMERALD = "#2C7A4B"
SAFFRON = "#D5A12A"
COBALT = "#2852A1"

GREEN_MOTIF = [EMERALD, SAFFRON]
GOLD_MOTIF = [SAFFRON, COBALT]
PATTERN_LAYOUT = (
    (GREEN_MOTIF, GOLD_MOTIF, GREEN_MOTIF),
    (GOLD_MOTIF, GREEN_MOTIF, GOLD_MOTIF),
    (GREEN_MOTIF, GOLD_MOTIF, GREEN_MOTIF),
)


def get_turtle():
    import turtle

    return turtle


def get_colors(colors: list[str]) -> list[str]:
    result: list[str] = []

    for accent_color in colors:
        result.append(accent_color)
        result.append(BASE_COLOR)

    return result + list(reversed(result))[1:]


def draw_square(turtle_module) -> None:
    with turtle_module.poly():
        for _ in range(4):
            turtle_module.forward(SQUARE_SIZE)
            turtle_module.right(90)


def build_row(colors: list[str], size: int, small_row_num: int, big_row_num: int, big_col_num: int) -> list[str]:
    full_width = size - (1 if big_col_num > 0 else 0)
    if small_row_num == 0:
        return [BASE_COLOR] * full_width if big_row_num == 0 else []

    if small_row_num == size - 1:
        return [BASE_COLOR] * full_width

    row: list[str] = []
    if big_col_num == 0:
        row.append(BASE_COLOR)

    offset = max((small_row_num if small_row_num < size / 2 else size - small_row_num) - 1, 0)

    row.extend(colors[:offset])
    row.extend([colors[small_row_num - 1]] * (size - (offset + 1) * 2))
    row.extend(reversed(colors[:offset]))
    row.append(BASE_COLOR)
    return row


def iter_tiles():
    big_row_num = 0
    big_col_num = 0
    x = 0.0
    y = 0.0
    size = 0

    for variant_row in PATTERN_LAYOUT:
        for variant in variant_row:
            colors = get_colors(variant)
            size = len(colors) + 2

            for small_row_num in range(size):
                row = build_row(colors, size, small_row_num, big_row_num, big_col_num)
                if not row:
                    continue

                row_y = y
                for col_num, sq_color in enumerate(row):
                    yield x + col_num * SQUARE_DIAGONAL, row_y, sq_color

                y -= SQUARE_DIAGONAL

            big_col_num += 1
            if big_col_num == len(PATTERN_LAYOUT[0]):
                big_row_num += 1
                big_col_num = 0

            y = big_row_num * SQUARE_DIAGONAL * size * -1 + max(big_row_num - 1, 0) * SQUARE_DIAGONAL
            x = big_col_num * SQUARE_DIAGONAL * size - max(big_col_num - 1, 0) * SQUARE_DIAGONAL


def tile_polygon(x: float, y: float) -> list[tuple[float, float]]:
    return [
        (x, y),
        (x + HALF_DIAGONAL, y - HALF_DIAGONAL),
        (x + SQUARE_DIAGONAL, y),
        (x + HALF_DIAGONAL, y + HALF_DIAGONAL),
    ]


def render_turtle() -> None:
    turtle = get_turtle()
    screen = turtle.getscreen()
    screen.bgcolor(BACKGROUND_COLOR)
    screen.tracer(0, 0)

    turtle.speed("fastest")
    turtle.hideturtle()
    turtle.penup()

    for x, y, sq_color in iter_tiles():
        turtle.goto(x, y)
        turtle.pendown()
        turtle.color(sq_color)
        with turtle.fill():
            turtle.left(45)
            draw_square(turtle)
            turtle.right(45)
        turtle.penup()

    screen.update()
    turtle.done()


def render_svg(output_path: Path) -> None:
    tiles = [(x, y, sq_color, tile_polygon(x, y)) for x, y, sq_color in iter_tiles()]
    min_x = min(point[0] for *_, points in tiles for point in points)
    max_x = max(point[0] for *_, points in tiles for point in points)
    min_y = min(point[1] for *_, points in tiles for point in points)
    max_y = max(point[1] for *_, points in tiles for point in points)
    padding = HALF_DIAGONAL
    width = max_x - min_x + padding * 2
    height = max_y - min_y + padding * 2

    polygons = []
    for _, _, sq_color, points in tiles:
        svg_points = " ".join(
            f"{point_x - min_x + padding:.2f},{point_y - min_y + padding:.2f}"
            for point_x, point_y in points
        )
        polygons.append(f'  <polygon points="{svg_points}" fill="{sq_color}" />')

    svg = "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.2f} {height:.2f}" width="{width:.2f}" height="{height:.2f}">',
            f'  <rect width="{width:.2f}" height="{height:.2f}" fill="{BACKGROUND_COLOR}" />',
            *polygons,
            "</svg>",
        ]
    )
    output_path.write_text(svg)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render the Dar Batha-inspired tiling pattern.")
    parser.add_argument("--svg", type=Path, help="Write an SVG render instead of opening turtle graphics.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.svg:
        render_svg(args.svg)
        return 0

    render_turtle()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
