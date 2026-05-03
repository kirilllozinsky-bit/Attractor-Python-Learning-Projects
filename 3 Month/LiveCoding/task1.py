#Ввод 2х чисел через пробел. Нужно вывести отношение первого числа ко второму (первое число больше, меньше или равно)
main_user_input = str(input('Enter 2 nums\n')).split(' ')
first_user_input = main_user_input[0]
second_user_input = main_user_input[1]

def numbers_change(first_user_input, second_user_input):

    if first_user_input > second_user_input:
        print('Your first number is bigger than second')
    elif first_user_input < second_user_input:
        print('Your first number is smaller than second')
    elif first_user_input == second_user_input:
        print('These numbers are the same')

numbers_change(first_user_input, second_user_input)