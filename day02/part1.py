import unittest

def run(data, instructions):
    distance = 1
    instruction = 0
    finalDistance = 0
    position = 1
    while True:
        if instructions[instruction] == data[position]:
            finalDistance = distance
            instruction = instruction + 1

        if instruction >= len(instructions):
            break

        position = position + 1
        if position >= len(data):
            position = 0

        distance = distance + 1
    return finalDistance;

if __name__ == '__main__':
    f = open("data")
    data = f.readline()
    f.close()

    f = open("instructions")
    instructions = f.readline()
    f.close()

    print(run(data, instructions))

class TestMethods(unittest.TestCase):

    def test_instructions(self):
        f = open("data")
        testdata = f.readline()
        f.close()

        testInstructions = "obbvb"
        self.assertEqual(run(testdata, testInstructions), 16)

        testInstructions = "roygbv"
        self.assertEqual(run(testdata, testInstructions), 11)

        testInstructions = "vbgyor"
        self.assertEqual(run(testdata, testInstructions), 30)

        testInstructions = "vvvvvv"
        self.assertEqual(run(testdata, testInstructions), 35)
