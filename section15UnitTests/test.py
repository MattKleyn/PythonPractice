import unittest
import main

class TestMain(unittest.TestCase):
    def setUp(self):
        print("testing next assumption")

    def test_superCoolFunc1(self):
        test_param1 = 12
        result = main.superCoolFunc(test_param1)
        self.assertEqual(result, 17)

    def test_superCoolFunc2(self):
        with self.assertRaises(TypeError):
            main.superCoolFunc('fgnrn')

    def test_superCoolFunc3(self):
        test_param1 = None
        result = main.superCoolFunc(test_param1)
        self.assertEqual(result, "Please enter a number that is greater than 0")

    def test_superCoolFunc4(self):
        test_param1 = ""
        result = main.superCoolFunc(test_param1)
        self.assertEqual(result, "Please enter a number that is greater than 0")

    def test_superCoolFunc5(self):
        test_param1 = 0
        result = main.superCoolFunc(test_param1)
        self.assertEqual(result, "Please enter a number that is greater than 0")

    def tearDown(self):
        print("cleaning up variables")

# if __name__ == '__main__':
#     unittest.main()