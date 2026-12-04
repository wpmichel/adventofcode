import unittest
from itertools import permutations

# region helpers

NEWLINE = "\n"
TREE = "#"
GROUND = ","

Program = list[list[str]]

Point = tuple[int, int]  # row, col


def parse(raw: str) -> Program:
    return list(map(list, raw.strip().split("\n")))


def is_square(ul: Point, ur: Point, ll: Point, lr: Point) -> bool:
    """
    return true if all points are corners of a square.
    """

    def same_row(p1: Point, p2: Point) -> bool:
        return p1[0] == p2[0]

    def row_distance(p1: Point, p2: Point) -> int:
        return p2[0] - p1[0]

    def same_col(p1: Point, p2: Point) -> bool:
        return p1[1] == p2[1]

    def col_distance(p1: Point, p2: Point) -> int:
        return p2[1] - p1[1]

    is_rectange = (
        same_row(ul, ur) and same_row(ll, lr) and same_col(ul, ll) and same_col(ur, lr)
    )

    if not is_rectange:
        return False

    top = row_distance(ul, ur)
    bottom = row_distance(ll, lr)
    left = col_distance(ul, ll)
    right = col_distance(ur, lr)
    return top == bottom and left == right and top == left


class TestHelpers(unittest.TestCase):
    def test_is_square(self):
        examples = [
            ((0, 0), (0, 1), (1, 0), (1, 1), True),
            ((0, 0), (0, 2), (1, 0), (1, 1), False),
            ((0, 0), (0, 2), (2, 0), (2, 2), True),
            ((1, 1), (1, 3), (3, 1), (3, 3), True),
        ]
        for p1, p2, p3, p4, soln in examples:
            with self.subTest(p1=p1, p2=p2, p3=p3, p4=p4, soln=soln):
                self.assertEqual(is_square(p1, p2, p3, p4), soln)


# endregion

# region part one


def part_one(program: Program) -> int:
    height = len(program)
    width = len(program[0])
    squares = 0
    for y, row in enumerate(program):
        for x, val in enumerate(row):
            if val == TREE:
                scale = 1
                # walk square with x,y as ur corner
                while y + scale < height and x + scale < width:
                    ul, ur, ll, lr = (
                        (y, x),
                        (y, x + scale),
                        (y + scale, x),
                        (y + scale, x + scale),
                    )
                    all_trees = all(
                        map(
                            lambda tup: program[tup[0]][tup[1]] == TREE,
                            [ul, ur, ll, lr],
                        )
                    )
                    if all_trees and is_square(ul, ur, ll, lr):
                        squares += 1
                    scale += 1

    return squares


class TestPartOne(unittest.TestCase):
    def test_simple_corners_case(self):
        program = parse("""
#...#
.....
.....
.....
#...#
        """)
        self.assertEqual(part_one(program), 1)

    def test_one_square(self):
        ONE_SQUARE = """
#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#
""".split(NEWLINE + NEWLINE)
        examples = [(program, 1) for program in ONE_SQUARE]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_one(parse(program)), soln)

    def test_two_squares(self):
        TWO_SQUARES = """
#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.
""".split(NEWLINE + NEWLINE)

        examples = [(program, 2) for program in TWO_SQUARES]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_one(parse(program)), soln)

    def test_validate_examples(self):
        examples = [
            (
                """#.#.#
.....
#.#.#
.....
#.#.#""",
                5,
            ),
            (
                """#####
#####
#####
#####
#####""",
                30,
            ),
        ]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_one(parse(program)), soln)


# endregion

# region part two


def part_two(program: Program) -> int:
    trees = [
        (y, x)
        for y, row in enumerate(program)
        for x, val in enumerate(row)
        if val == TREE
    ]
    tree_set = set(trees)

    # Treat each ordered pair (p, q) as one side of a square. Rotating the
    # side vector (dr, dc) by 90 degrees gives (dc, -dr); the other two
    # corners are p and q shifted by that rotated vector.
    sides_found = 0
    for (pr, pc), (qr, qc) in permutations(trees, 2):
        dr, dc = qr - pr, qc - pc
        if (pr + dc, pc - dr) in tree_set and (qr + dc, qc - dr) in tree_set:
            sides_found += 1

    # With a fixed rotation direction, each square is found once per side.
    return sides_found // 4


class TestPartTwo(unittest.TestCase):
    def test_simple_corners_case(self):
        program = parse("""
#...#
.....
.....
.....
#...#
        """)
        self.assertEqual(part_one(program), 1)

    def test_one_square(self):
        ONE_SQUARE = """
#...#
.....
.....
.....
#...#
.#...
....#
.....
#....
...#.
..#..
.....
#...#
.....
..#..
....#..
.......
#......
.......
......#
.......
..#....
""".split(NEWLINE + NEWLINE)
        examples = [(program, 1) for program in ONE_SQUARE]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_two(parse(program)), soln)

    def test_six_squares(self):
        SIX_SQUARES = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""".split(NEWLINE + NEWLINE)

        examples = [(program, 6) for program in SIX_SQUARES]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_two(parse(program)), soln)

    def test_validate_examples(self):
        examples = [
            (
                """#.###
.##.#
##.##
.#.#.
.##.#""",
                5,
            ),
            (
                """#######
#######
#######
#######
#######
#######
#######""",
                196,
            ),
        ]

        for program, soln in examples:
            with self.subTest(program=program, soln=soln):
                self.assertEqual(part_two(parse(program)), soln)


# endregion

if __name__ == "__main__":
    unittest.main(exit=False)
    with open("input.txt") as f:
        program = parse(f.read())
    print(part_one(program))
    print(part_two(program))
