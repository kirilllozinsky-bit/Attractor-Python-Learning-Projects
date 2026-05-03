#1 \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
#
# user_list = list(range(1, 101))
#
# left = 0
# right = len(user_list) - 1
# attempts = 0
#
# def communication(computer_guess):
#     print(f'Is it {computer_guess}?')
#     player_input = input(str('> '))
#     return player_input
#
# while left <= right:
#     attempts += 1
#     middle_index = (left + right) // 2
#     computer_guess = user_list[middle_index]
#
#     user_input = communication(computer_guess)
#     if user_input == 'less':
#         right = middle_index - 1
#     elif user_input == 'greater':
#         left = middle_index + 1
#     elif user_input == 'yes':
#         print(f'Got it in {attempts} attempts')
#         break
#     else:
#         print(f'Sorry, I didn\'t understand {user_input}, please, try again')

# \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

user_list = list(range(1, 101))
attempts = 0
verified = []

def communication(computer_guess):
    print(f'Is it {computer_guess}?')
    player_input = input(str('> '))
    return player_input

tens = list(range(10, 101, 10))
numbers = []
for number in user_list:
    if number % 10 != 0:
        numbers.append(number)

potential_guesses = tens + numbers

while potential_guesses:
    guess = potential_guesses[0]
    if guess in verified:
        potential_guesses.pop(0)
        continue

    attempts += 1
    verified.append(guess)
    reply = communication(guess)

    new_guesses = []
    if reply == 'yes':
        print(f'Got it in {attempts} attempts')
        break
    elif reply == 'greater':
        for number in potential_guesses:
            if number > guess and number not in verified:
                new_guesses.append(number)
    elif reply == 'less':
        for number in potential_guesses:
            if number < guess and number not in verified:
                new_guesses.append(number)
    else:
        print("Type: 'less', 'greater' or 'yes'")
        continue

    potential_guesses = new_guesses

#3\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
import random
import sys

def communication(computer_guess):
    print(f'Is it {computer_guess}?')
    player_input = input('> ').strip().lower()
    if player_input == 'exit':
        print("Exiting game...")
        sys.exit()
    return player_input

def binary_user_game():
    user_list = list(range(1, 101))
    left = 0
    right = len(user_list) - 1
    attempts = 0

    print("Think of a number from 1 to 100 and I’ll try to guess it!")
    while left <= right:
        attempts += 1
        middle_index = (left + right) // 2
        computer_guess = user_list[middle_index]

        user_input = communication(computer_guess)
        if user_input == 'less':
            right = middle_index - 1
        elif user_input == 'greater':
            left = middle_index + 1
        elif user_input == 'yes':
            print(f'Got it in {attempts} attempts!')
            break
        else:
            print("Please enter: 'less', 'greater', or 'yes'.")

def binary_pc_game():
    number = random.randint(1, 100)
    attempts = 0
    print("Hello user, you need to guess a number between 1 and 100!")

    while True:
        user_answer = input("Your guess: ").strip().lower()
        if user_answer == 'exit':
            print("Exiting game...")
            sys.exit()
        if not user_answer.isdigit():
            print("Enter a valid number!")
            continue

        user_answer = int(user_answer)
        attempts += 1

        if user_answer < number:
            print("greater")
        elif user_answer > number:
            print("less")
        else:
            print(f"yes — You got it in {attempts} attempts!")
            break

def main_menu():
    while True:
        title = 'Welcome to Guessing Game'
        print(f"\n{title:*^50}")
        print("1. PC guesses your number (Binary Search)")
        print("2. You guess PC number")
        print("Type 'exit' to quit.")

        choice = input("Choose mode (1/2): ").strip().lower()
        if choice == '1':
            binary_user_game()
        elif choice == '2':
            binary_pc_game()
        elif choice == 'exit':
            print("Exiting game...")
            sys.exit()
        else:
            print("Invalid input. Try again.")

main_menu()

#4\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\
import random
import sys

def communication(computer_guess):
    print(f'Is it {computer_guess}?')
    player_input = input('> ').strip().lower()
    if player_input == 'exit':
        print("Exiting game...")
        sys.exit()
    return player_input

def binary_user_game():
    user_list = list(range(1, 101))
    left = 0
    right = len(user_list) - 1
    attempts = 0

    print("Think of a number from 1 to 100 and I’ll try to guess it!")
    while left <= right:
        attempts += 1
        middle_index = (left + right) // 2
        computer_guess = user_list[middle_index]

        user_input = communication(computer_guess)
        if user_input == 'less':
            right = middle_index - 1
        elif user_input == 'greater':
            left = middle_index + 1
        elif user_input == 'yes':
            print(f'Got it in {attempts} attempts!')
            break
        else:
            print("Please enter: 'less', 'greater', or 'yes'.")

def binary_pc_game():
    number = random.randint(1, 100)
    attempts = 0
    print("Hello user, you need to guess a number between 1 and 100!")

    while True:
        user_answer = input("Your guess: ").strip().lower()
        if user_answer == 'exit':
            print("Exiting game...")
            sys.exit()
        if not user_answer.isdigit():
            print("Enter a valid number!")
            continue

        user_answer = int(user_answer)
        attempts += 1

        if user_answer < number:
            print("greater")
        elif user_answer > number:
            print("less")
        else:
            print(f"yes — You got it in {attempts} attempts!")
            break

def main_menu():
    while True:
        title = 'Welcome to Guessing Game'
        print(f"\n{title:*^50}")
        print("1. PC guesses your number (Binary Search)")
        print("2. You guess PC number")
        print("Type 'exit' to quit.")

        choice = input("Choose mode (1/2): ").strip().lower()
        if choice == '1':
            binary_user_game()
        elif choice == '2':
            binary_pc_game()
        elif choice == 'exit':
            print("Exiting game...")
            sys.exit()
        else:
            print("Invalid input. Try again.")

def round_counting():
    print("\nHow many rounds would you like to play? (1–10, default = 3)")
    user_input = input("Enter number of rounds: ")
    if user_input == 'exit':
        exit()
    rounds = int(user_input) if user_input.isdigit() and 1 <= int(user_input) <= 10 else 3

    user_score = 0
    pc_score = 0
    draws = 0

    for round_num in range(1, rounds + 1):
        pc_attempts = binary_user_game()
        user_attempts = binary_pc_game()

        if pc_attempts < user_attempts:
            print(f"User wins this round! ({pc_attempts} vs {user_attempts} attempts)")
            pc_score += 1
        elif user_attempts < pc_attempts:
            print(f"PC wins this round! ({user_attempts} vs {pc_attempts} attempts)")
            user_score += 1
        else:
            print(f"It\'s a draw! (Both used {user_attempts} attempts)")
            draws += 1

main_menu()



















