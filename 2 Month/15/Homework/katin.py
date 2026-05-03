def binary_search():
    print(f'Загадай число от 1 до 100')
    low = 1
    high = 100
    steps = 0

    while True <= high:
        steps += 1
        guess  = (low + high) // 2
        print(f'It is {guess}? ')

        num = input('> ')

        if num == 'yes':
            print(f'Got it in {steps} steps')
            break
        elif num == 'greater':
            low = guess + 1
        elif num == 'less':
            high = guess - 1
        else:
            print('Пишите только "greater" или "less"')

binary_search()