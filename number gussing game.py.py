import random
num = random.randint(1,20)
guess =0
while guess !=num:
    guess = int (input("guess a number(1-20):"))
    print ("too low !"if guess<num else "too high" if guess>num else"you win!")