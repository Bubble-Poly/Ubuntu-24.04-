# -*- coding: UTF-8 -*-
import random
x = random.randint(0,100)
guess = int(input())
while guess != x:
    if (guess < x):
        print("小了")
    else:
        print("大了")
    guess = int(input())
print(guess)
input()
