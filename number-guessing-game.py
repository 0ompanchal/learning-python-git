import random

secret_number = random.randint(1,11)

print("Welcome to number Guessing Game ! " )
print("Select the number between 1 to 10 :")

while True:
    guessing_number = int(input("Enter  your Guessing Number :"))

    if guessing_number <1 or guessing_number > 10:
        print("Please select a number between 1 to 10")
        continue

    if guessing_number < secret_number:
        print("your guessing number is low , select a higher number")
    elif guessing_number > secret_number:
        print("your guessing number is high , select a lower number")
    else:
        print("Congratulation ! you have guessed correct Number")
        break