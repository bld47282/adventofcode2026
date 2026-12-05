import unittest
from part1 import run

def sort(instructions):
    counts = Counter()
    for x in instructions:
        counts[x] = counts[x] + 1

    letter = "r"
    result = ""

    while letter != "!":
        if counts[letter] != 0:
            result = result + letter
            counts[letter] = counts[letter] - 1
        else:
            letter = getNextBest(letter)

    return result
    
def getNextBest(letter):
    match letter:
        case "r":
            return "v"
        case "o":
            return "!"
        case "y":
            return "o"
        case "g":
            return "y"
        case "b":
            return "g"
        case "v":
            return "b"

class Counter(dict):
    def __missing__(self, key):
        return 0

if __name__ == '__main__':
    f = open("data")
    data = f.readline()
    f.close()
    
    f = open("instructions")
    instructions = f.readline()
    f.close()

    print(run(data, sort(instructions)))

class TestMethods(unittest.TestCase):

    def test_instructions(self):
        f = open("data")
        testdata = f.readline()
        f.close()

        testInstructions = "rybryb"
        self.assertEqual(run(testdata, sort(testInstructions)), 32)

        testInstructions = "vrvbvg"
        self.assertEqual(run(testdata, sort(testInstructions)), 33)

        testInstructions = "groovyyoyo"
        self.assertEqual(run(testdata, sort(testInstructions)), 55)

        testInstructions = "roygbvroygbvroygbv"
        self.assertEqual(run(testdata, sort(testInstructions)), 103)
