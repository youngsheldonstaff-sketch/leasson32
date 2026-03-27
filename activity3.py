import random

class fruitquiz:
    def __init__(self):
        self.fruits = {"apple":"red","bannana":"yellow","dragonfruit":"white"}

    def quiz(self):
        while(True):
            fruit,color = random.choice(list(self.fruits.items()))
            print(f"what is the color of {fruit}")
            answer = input()
            if answer.lower() == color:
                print("you are correct")
            else:
                print("wrong answer")

            option = int(input("0 = play again or 1 to end"))
            if option:
                break

print("--- welcome to fruit quiz ---")

fq = fruitquiz()

fq.quiz()
