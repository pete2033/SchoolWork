import unittest
from testing import *



class TestMyProgram(unittest.TestCase):
    def testUpperCase(self):
        result=makeUpper("hello")
        self.assertEqual(result, "HELLO")

    def testAdder(self):
        result=add(4,3)
        self.assertEqual(result,7)
    

unittest.main()