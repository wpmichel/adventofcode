import unittest 
from typing import Any




#region helpers

Program = any

def parse(raw: str) -> Program: 
    pass


class TestHelpers(unittest.TestCase): 
    def test_foo(self): 
        examples = [
           
        ]
        for , soln in examples: 
            with self.subTest(, soln=soln): 
                self.assertEqual(, soln)

#endregion

#region part one

def part_one(program: Program) -> int: 
    pass

class TestPartOne(unittest.TestCase): 
    def test_validate_examples(self): 
        examples = [
            
        ]
        for program, soln in examples: 
            with self.subTest(program=program, soln=soln): 
                self.assertEqual(part_one(parse(program)), soln)
        

#endregion

#region part two 

def part_two(program: Program) -> int: 
   pass

class TestPartTwo(unittest.TestCase): 
    def test_validate_examples(self): 
        examples = [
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