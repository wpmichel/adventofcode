from collections import Counter
from pprint import pprint as print
import unittest 

#region part 1 

TEST_INPUT = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

def parse(input: str) -> list[int]: 
    return list(map(int, input.strip().split('\n')))

def part1(input: list[int]) -> int: 
    counter = Counter(input)
    counter = sorted(counter.items(), key=lambda tup: tup[1], reverse=True) 
    result = 1
    for i in range(3): 
        result *= counter[i][0]
    return result

class PartOne(unittest.TestCase): 
    def test_part_one(self): 
        self.assertEqual(part1(parse(TEST_INPUT)), 186276)

#regionend

#region part 2

def part2(input: list[int], selected: int = 3, desc: bool = True) -> int: 
    counter = Counter(input)
    counter = sorted(counter.items(), key=lambda tup: tup[1], reverse=desc) 
    result = 1
    for i in range(selected): 
        result *= counter[i][0]
    return result

class PartTwo(unittest.TestCase): 
    def test_part_two(self): 
        self.assertEqual(part2(parse(TEST_INPUT), desc=False), 193050)

#regionend

if __name__ == "__main__":
    unittest.main(exit=False)
    with open('input.txt') as f: 
        raw = f.read()
    print(part1(parse(raw)))
    print(part2(parse(raw), desc=False))

