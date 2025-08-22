import random
your_name = input('your name')
secret = 20
print("guess the secret number between 1 to 100")
while True:
        guess = int(input("Enter your guess: "))
        if guess<secret:
            print(f" {your_name} too low")
        elif guess>secret:
            print(f" {your_name} too high")
        else:
            print("correct")
            break
    
    