import random

# Set a random number between 1 and 10
secret_number = random.randint(1, 10)
number_input = 0
attempts = 5

while number_input != secret_number and attempts > 0:
    number_input = input("Guess a number (1 - 10) : ")

    # Takes an input for quitting the program
    if number_input == "quit":
        print("Succesfully quitting the game")
        break

    try: # Try to convert the user input to an integer
        number_input = int(number_input)
    except: # Handled non-integer input by the user
        print(f'Please enter a number \nYou still have {attempts} attempts left \nOr type "quit" to quit the game')
        continue

    # Check if the user input is out of range, too high, too low, or correct
    if number_input > 10 or number_input < 1:
        print("Try guess from 1 - 10")
    elif number_input > secret_number :
        print("Too high")
    elif number_input < secret_number  :
        print("Too low")
    elif number_input == secret_number:
        print(f'Congratulations, you guess the right number which is {secret_number}')
        break

    attempts -= 1  
    # Print the number of how many the user has attempts left, and if the user has no attempts left, print the correct number
    print(f'You have {attempts} attempts left')
    if attempts == 0:
        print(f'Game over, the correct number is {secret_number}')

    


