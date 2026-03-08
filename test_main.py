import math
import unittest

import main


class MainTests(unittest.TestCase):
    def test_get_colors_builds_a_symmetric_palette(self):
        self.assertEqual(
            main.get_colors([main.EMERALD, main.SAFFRON]),
            [
                main.EMERALD,
                main.BASE_COLOR,
                main.SAFFRON,
                main.BASE_COLOR,
                main.SAFFRON,
                main.BASE_COLOR,
                main.EMERALD,
            ],
        )

    def test_square_diagonal_matches_the_square_size(self):
        self.assertTrue(math.isclose(main.SQUARE_DIAGONAL, main.SQUARE_SIZE * math.sqrt(2)))

    def test_iter_tiles_emits_expected_number_of_diamonds(self):
        self.assertEqual(sum(1 for _ in main.iter_tiles()), 625)

    def test_tile_polygon_has_expected_width(self):
        polygon = main.tile_polygon(0, 0)
        self.assertEqual(polygon[0], (0, 0))
        self.assertTrue(math.isclose(polygon[2][0], main.SQUARE_DIAGONAL))


if __name__ == "__main__":
    unittest.main()
