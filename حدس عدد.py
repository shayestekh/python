import random

name=str(input(" please enter your name"))
print(f"welcom {name}")

min=1
max=100

a=random.randint(min,max)
guess=int(input(f"guess a number between {min} to {max}"))

while True:
    if guess<min or guess>max:
        print("just between 1 to 100")
        guess=int(input(f"guess a number between {min} to {max}"))
        continue
    
    if guess==a:
        print("perfect!you win")
        break
    
    elif guess>a:
        print("go lower")
        guess=int(input(f"guess a number between {min} to {max}"))
        continue
    else:
        print("go higher")
        guess=int(input(f"guess a number between {min} to {max}"))
        continue
