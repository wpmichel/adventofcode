import unittest 
from collections import Counter 
from operator import itemgetter

#region helpers
RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET = 'r', 'o', 'y', 'g', 'b', 'v'

#TODO dict[RED | ORANGE..., int]
WAYPOINTS: dict[str, int] = { waypoint: idx for  idx, waypoint in enumerate([RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET]) }

Program = list[str]

#TODO return type should be a list of the above constants
def parse(raw: str) -> Program: 
    return list(raw) 

#TODO should be of type RED | ORANGE etc
def distance(start, end) -> int: 
    if start == end: 
        return len(WAYPOINTS.values())

    start_idx, end_idx = WAYPOINTS[start], WAYPOINTS[end]
    if start_idx < end_idx: 
        return end_idx - start_idx
    return 6 - abs(end_idx - start_idx)

class TestHelpers(unittest.TestCase): 
    def test_distance(self): 
        examples = [
            (RED, ORANGE, 1), 
            (ORANGE, BLUE, 3),
            (BLUE, BLUE, 6), 
            (BLUE, VIOLET, 1), 
            (VIOLET, BLUE, 5)
        ]
        for start, end, soln in examples: 
            with self.subTest(start=start, end=end, soln=soln): 
                self.assertEqual(distance(start, end), soln)

#endregion

#region part one

def part_one(program: Program) -> int: 
    current_waypoint = RED 
    total_distance = 0
    for next_waypoint in program: 
        total_distance += distance(current_waypoint, next_waypoint)
        current_waypoint = next_waypoint
    return total_distance    

class TestPartOne(unittest.TestCase): 
    def test_validate_examples(self): 
        examples = [
            ("obbvb", 16), 
            ("roygbv", 11), 
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ]
        for program, soln in examples: 
            with self.subTest(program=program, soln=soln): 
                self.assertEqual(part_one(parse(program)), soln)
        

#endregion

#region part two 

def part_two(program: Program) -> int: 
    waypoint_counts = Counter(program) 
    current_waypoint = RED 

    #TODO fix this type
    distance_map: dict[str, list[tuple[str, int]]] = { waypoint: [] for waypoint in WAYPOINTS }
    for start in WAYPOINTS: 
        for end in WAYPOINTS: 
            distance_map[start].append((end, distance(start, end)))
        distance_map[start].sort(key=itemgetter(1), reverse=True)

    distance_traveled = 0
    while sum(waypoint_counts.values()) > 0: 
        for next_best, travel in distance_map[current_waypoint]: 
            if waypoint_counts[next_best] > 0: 
                distance_traveled += travel 
                waypoint_counts[next_best] -= 1 
                current_waypoint = next_best
                break 
    return distance_traveled

class TestPartTwo(unittest.TestCase): 
    def test_validate_examples(self): 
        examples = [
            ("rybryb", 32), 
            ("vrvbvg", 33), 
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ]
        for program, soln in examples: 
            with self.subTest(program=program, soln=soln): 
                self.assertEqual(part_two(parse(program)), soln)
        

#endregion

if __name__ == "__main__": 
    unittest.main(exit=False)
    with open('input.txt') as f: 
        program = parse(f.read())
    print(part_one(program))
    print(part_two(program))