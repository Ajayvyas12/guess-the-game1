secret_number = 7
attempts = 3

for i in range(attempts):
    guess = int(input("Guess the number: "))

    if guess == secret_number:
        print("You won!")
        break
    else:
        print("Wrong!")

else:
    print("The secret number was 7.")
