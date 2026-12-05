import unittest 
from itertools import batched, chain

#region helpers

RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET = 'r', 'o', 'y', 'g', 'b', 'v'
UNKNOWN = '?'
NEWLINE = '\n'

Instruction = list[str]
Program = list[Instruction]

def parse(raw: str) -> Program: 
    return list(map(list, raw.strip().split(NEWLINE)))

#TODO theres got to be a better way of doing this
def find_shortest_sequence_length(instruction: Instruction) -> int: 
    """
    Batch instruction, checking for equality across chunks. Reduce batch size on each iteration
    """
    instruction = list("".join(instruction).strip(UNKNOWN)) # we can chop starting / trailing ? 
    min_sequence = len(instruction)
    if min_sequence == 0: 
        return 1 # all ?, return 1
    for i in range(1, len(instruction)): 
        batches = list(batched(instruction, i))
        first = list(batches[0])
        valid = True
        for batch in batches[1:]: # first already consumed
            for idx, letter in enumerate(batch): 
                comparison = first[idx]
                if comparison == UNKNOWN and letter != UNKNOWN: 
                    first[idx] = letter # update first, so we can detect ? positional conflict later
                    continue 
                if letter != UNKNOWN and letter != comparison: 
                    valid = False
                    break
        
        if valid: 
            min_sequence = len(first)
            break
    
    return min_sequence
 
class TestHelpers(unittest.TestCase): 
    def test_find_shortest_sequence_length(self): 
        examples = [
            (list("rgbrgbrgbr"), 3),
            (list("?rv"), 2),    
            (list("o??v???y"), 5),   
            (list("??bg?v??"), 4),   
            (list("??b?????"), 1),   
            (list("???"), 1)    
        ]

        for instruction, soln in examples: 
            with self.subTest(instruction=instruction, soln=soln): 
                self.assertEqual(find_shortest_sequence_length(instruction), soln)

#endregion

#region part one

def part_one(program: Program) -> int: 
    return sum(map(find_shortest_sequence_length, program))

class TestPartOne(unittest.TestCase): 
    def test_validate_example(self): 
        raw = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
        program = parse(raw)
        self.assertEqual(part_one(program), 16)
        

#endregion

#region part two 

def part_two(program: Program) -> int: 
   instruction = chain.from_iterable(program)
   return find_shortest_sequence_length(instruction)

class TestPartTwo(unittest.TestCase): 
    def test_validate_examples(self): 
        self.assertEqual(part_two(parse("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r")), 16)
        

#endregion

if __name__ == "__main__": 
    unittest.main(exit=False)
    with open('input.txt') as f: 
        program = parse(f.read())
    print(part_one(program))
    print(part_two(program))