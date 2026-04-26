""" 
Number guessing game.
lower/higher or correct based answer.
"""

import random

class Game:
    def __init__(self, low=1000, high=10000):
        self.low = low
        self.high = high
        self.number = random.randint(low, high)
        print(f"The number is {self.number}.")

    def guess(self, guess):
        if guess < self.number:
            return "higher"
        elif guess > self.number:
            return "lower"
        else:
            return "correct"
        
def main():
    game = Game()
    print(f"Guess a number between {game.low} and {game.high}.")
    
    while True:
        try:
            user_input = int(input("Your guess: "))
            result = game.guess(user_input)
            print(result)
            if result == "correct":
                break
        except ValueError:
            print("Please enter a valid integer.")
            
if __name__ == "__main__":
    main()