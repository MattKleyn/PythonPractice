from random import randint
import sys
# generate a number 1~10
# input from user?
# check that input is a number 1~10

def guess(chosen, guess):
    if 0 < guess < 11:
        if guess == chosen:
            print('you are a genius!')
            return True
    else:
        print('hey bozo, I said 1~10')
        return False

if __name__ == "__main__":
    answer = randint(1, 10)
    while True:
        try:
            userGuess = int(input('guess a number 1~10:  '))
            if guess(answer, userGuess):
                break
        except ValueError:
            print('please enter a number')
            continue