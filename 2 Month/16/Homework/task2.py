import random

random_numbers = [random.randint(1, 100), 7]

def binary_algorithm(main_target):
    user_list = list(range(1, 101))

    left = 0
    right = len(user_list) - 1
    attempts = 0

    while left <= right:
        attempts += 1
        middle_index = (left + right) // 2
        computer_guess = user_list[middle_index]

        if computer_guess > main_target:
            right = middle_index - 1
        elif computer_guess < main_target:
            left = middle_index + 1
        else:
            return attempts


# \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

def number_by_tens_algorithm(main_target):
    user_list = list(range(1, 101))
    attempts = 0
    verified = []

    tens = list(range(10, 101, 10))
    numbers = []
    for number in user_list:
        if number % 10 != 0:
            numbers.append(number)

    potential_guesses = tens + numbers

    index = 0
    while index < len(potential_guesses):
        guess = potential_guesses[index]
        if guess in verified:
            index += 1
            continue

        attempts += 1
        verified.append(guess)

        if guess == main_target:
            return attempts
        elif guess < main_target:
            potential_guesses = [number for number in potential_guesses if number > guess and number not in verified]
            index = 0
        elif guess > main_target:
            potential_guesses = [number for number in potential_guesses if number < guess and number not in verified]
            index = 0



#\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

binary_results = []
number_by_tens_results = []

print('Using: Binary Search Algorithm')
for number in random_numbers:
    iterations = binary_algorithm(number)
    binary_results.append(binary_algorithm(iterations))
    print(f'Got {number} in {iterations} steps')

print('Using: Number By Tens Algorithm')
for number in random_numbers:
    iterations = number_by_tens_algorithm(number)
    number_by_tens_results.append(number_by_tens_algorithm(iterations))
    print(f'Got {number} in {iterations} steps')

average_binary = sum(binary_results) / len(binary_results)
average_number_by_tens = sum(number_by_tens_results) / len(number_by_tens_results)


print(f"\nAverage steps (Binary Search Algorithm): {average_binary:.2f}\n")
print(f"Average steps (Number By Tens Algorithm): {average_number_by_tens}\n")
if average_binary > average_number_by_tens:
    print('Number By Tens Algorithm - wins')
elif average_binary < average_number_by_tens:
    print('Binary Search Algorithm - wins')


