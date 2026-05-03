#Программа загадывает число от 1 до 10. Пользователь должен угадать. После каждой попытки программа говори
# т “Больше” или “Меньше”.
import random

def pc_number_var():
    pc_number = random.randint(1, 10)
    return pc_number

pc_number = pc_number_var()
while True:
    print('i suggested a number for you')
    print('Enter your number ')
    user_input = int(input())
    if user_input < pc_number:
        print('bigger')
    elif user_input > pc_number:
        print('smaller')
    elif user_input == pc_number:
        print('You suggested correctly')
        break



