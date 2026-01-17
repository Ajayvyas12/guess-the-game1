secret_number = 7
attempts = 3

for i in range(attempts):
    user_input = input("Guess the number: ")
 try:
        guess = int(user_input)
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue
if guess == secret_number:
        print("You won!")
        break
    else:
        print("Wrong!")
else:
    print("The secret number was 7.")


