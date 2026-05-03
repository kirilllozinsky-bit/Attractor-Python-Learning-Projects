from datetime import datetime, timedelta

# print('John says: \'hello\'')
# print("John says: \"hello\"")
#
# name = 'John'
#
# print(f'{name} says \\\\\\ {{hello}}')
#
# print(f'Hello \105')
# print(f'hello \N{greek small letter alpha}')
# print('α')
#
# lorem = 'fjesifuFHieuaHOFuiHfuinUIFONEUIFNESUIFNuISNFUenUFNsuieFNUisenfuiNEifnEUSifEIo' \
#          'DNWANDWANUDNWAUDNUAWINFUNFUENUFNUFNUEWNFUIWNFUIEWNFIWFIEWJFOIJWOFJEWOIJFIOWEJFOIEWJFI' \
#
#
# print(lorem)
#
#
# print('{0} love {1}'.format('I', 'python'))
# print('{1} love {0}'.format('python', 'I'))
# print('{who} love {what}'.format(what='python', who='I'))
# print('{0} is {1} {1} {1}'.format('python', 'good'))

# print('\a')
#
# print('{:.5f}'.format(3.14151617))
# print(f'{3.14151617:.5f}')
#
# print('{:04d}'.format(31))
# print(f'{31:04d}')

# print(f'{"hello":=<50}')
# print(f'{"hello":=^50}')
# print(f'{"hello":=>50}')
# print(f'{"hello":<11} world')

# now = datetime.now()
# print(now)
# print(type(now))
#
# print(now.year)
# print(now.month)
# print(now.day)
# print(now.hour)
# print(now.minute)
# print(now.second)
# print(now.microsecond)

# print(datetime.utcnow())

# print(str(now))
# print(f'{now.day}-{now.month}-{now.year}')
# print(now.strftime('%d-%m-%Y %H:%M:%S'))
# print(now.strftime('%D'))
#
# print(now.strftime(f'%D-%B'))
# print(now.strftime('%D %B'))

# print(type(a))

date = datetime.strptime('28.10.2024 10:11:12', '%d.%m.%Y %H:%M:%S')
# print(type(date))
# print(date)
#
# print(date.year)
# print(date.month)
# print(date.day)
# print(date.hour)
# print(date.minute)
# print(date.second)

# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(*my_list)
# print(*my_list, sep='==')
# print(*my_list, sep='***', end='@gmail.com')

today = datetime.today()
# now = datetime.now
# print(today)
#
# three_days_ago = today - timedelta(days=3)
# print(three_days_ago)
# print(three_days_ago.date())
# print(three_days_ago.time())

# date1 = datetime(2024, 6, 1)
# date2 = datetime(2025, 6, 9)
# delta = date2 - date1
# print(delta)

delta = timedelta(hours=1, minutes=30)
print(delta)
print(type(delta))

print(delta.total_seconds())

