from datetime import datetime

month_number = []

def month_return(month_number):
    months = {
        1: 'Января',
        2: 'Февраля',
        3: 'Марта',
        4: 'Апреля',
        5: 'Мая',
        6: 'Июня',
        7: 'Июля',
        8: 'Августа',
        9: 'Сентября',
        10: 'Октября',
        11: 'Ноября',
        12: 'Декабря',
    }
    return months[month_number]

user_input = input('Введите вашу дату рождения в формате день/месяц/год, всё в числах!: ')
birth_date = datetime.strptime(user_input, "%d/%m/%Y")

year = birth_date.year
day = birth_date.day
month = month_return(birth_date.month)

print(f"Вы родились в {year} году, {day} {month}.")