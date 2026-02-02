import unittest
import guessGameMain


class TestMain(unittest.TestCase):
    def testGuess1(self):
        answer = 5
        test_param1 = 5
        result = guessGameMain.guess(answer, test_param1)
        self.assertTrue(result)

    def testGuess2(self):
        answer = 5
        test_param1 = 0
        result = guessGameMain.guess(answer, test_param1)
        self.assertFalse(result)

    def testGuess3(self):
        answer = 5
        test_param1 = 20
        result = guessGameMain.guess(answer, test_param1)
        self.assertFalse(result)

    def testGuess4(self):
        answer = 5
        test_param1 = "20"
        result = guessGameMain.guess(answer, test_param1)
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()