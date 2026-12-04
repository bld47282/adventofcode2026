import unittest

data = open

def run(data, instructions):
    return 0

class TestMethods(unittest.TestCase):

    def test_instructions(self):
        testdata = open("testdata")

        testInstructions = "obbvb"
        self.assertEqual(run(testdata, testInstructions), 16)

        testInstructions = "roygbv"
        self.assertEqual(run(testdata, testInstructions), 11)

        testInstructions = "vbgyor"
        self.assertEqual(run(testdata, testInstructions), 30)

        testInstructions = "vvvvvv"
        self.assertEqual(run(testdata, testInstructions), 35)
