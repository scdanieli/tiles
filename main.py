from turtle import (
    color,
    fill,
    forward,
    goto,
    hideturtle,
    left,
    pendown,
    penup,
    poly,
    right,
    speed,
)

SQUARE_DIAGONAL = 14.14
BASE_COLOR = "black"

def get_colors(colors: list[str]):
    result = []

    for accent_color in colors:
        result.append(accent_color)
        result.append(BASE_COLOR)

    return result + list(reversed(result))[1:]


def draw_square():
    with poly():
        for _ in range(4):
            forward(10)
            right(90)


def draw_squares(amount: int, sq_color: str):
    for _ in range(amount):
        color(sq_color)
        with fill():
            left(45)
            draw_square()
            right(45)
        forward(SQUARE_DIAGONAL)


def main():
    speed("fastest")
    hideturtle()

    big_row_number = 0
    big_col_number = 0
    x = 0
    y = 0

    for variant in (
        ["green", "yellow"],
        ["yellow", "blue"],
        ["green", "yellow"],
        ["yellow", "blue"],
        ["green", "yellow"],
        ["yellow", "blue"],
        ["green", "yellow"],
        ["yellow", "blue"],
        ["green", "yellow"],
    ):
        colors = get_colors(variant)
        size = len(colors) + 2

        for small_row_num in range(size):
            penup()
            goto(x, y)
            pendown()

            full_width = size - (1 if big_col_number > 0 else 0)
            if small_row_num == 0:
                if big_row_number == 0:
                    # leading base-color row, only for the first big row
                    draw_squares(full_width, BASE_COLOR)
                    y -= SQUARE_DIAGONAL
                continue

            if small_row_num == (size - 1):
                # trailing base-color row
                draw_squares(full_width, BASE_COLOR)
                y -= SQUARE_DIAGONAL
                continue

            if big_col_number == 0:
                # leading base-color column
                draw_squares(1, BASE_COLOR)

            offset = max((small_row_num  if small_row_num < size / 2 else size - small_row_num) - 1, 0)

            # leading fill
            for sq_color in colors[:offset]:
                draw_squares(1, sq_color)

            # main color
            draw_squares(size - (offset + 1) * 2, colors[small_row_num - 1])

            # trailing fill
            for sq_color in reversed(colors[:offset]):
                draw_squares(1, sq_color)
            
            # trailing base-color column
            draw_squares(1, BASE_COLOR)

            y -= SQUARE_DIAGONAL

        big_col_number += 1
        if big_col_number == 3:
            big_row_number += 1
            big_col_number = 0

        # the added second term corrects the missing small leading row/col for subsequent big rows/cols
        y = big_row_number * SQUARE_DIAGONAL * size * -1 + max(big_row_number - 1, 0)  * SQUARE_DIAGONAL
        x = big_col_number * SQUARE_DIAGONAL * size - max(big_col_number - 1, 0) * SQUARE_DIAGONAL

if __name__ == "__main__":
    main()
