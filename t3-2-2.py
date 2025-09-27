# -*- coding: UTF-8 -*-
import random
x = random.randint(0,100)
guess = None
while guess != x:
    guess = input()
    guess = str(guess)
    if not guess.isdigit() and '-' not in guess:
        print("The score must be composed of digits")
    else:
        guess = int(guess)
        if guess>100 or guess<0:
            print("The score is out of range") 
        else:
            if (guess < x):
                print("小了")
            else:
                print("大了")
print(guess)
input()
