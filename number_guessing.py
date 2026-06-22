import random
secret_number=random.randint(1,100)
attempts=0
print("Welcome to Number guessing Game!")
print("I have selected a number between 1 and 100")
while True:
    guess=int(input("Enter your guess:"))
    attempts+=1
    if guess<secret_number:
        print("Too Low!")
    elif guess>secret_number:
        print("Too high!")
    else:
        print(f"Congratulations! You guessed it in {attempts} attempts.")
        break        