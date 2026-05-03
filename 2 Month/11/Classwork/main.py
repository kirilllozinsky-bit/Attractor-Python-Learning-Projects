some_string = """
Hello, my name
  Edvard
    i am
      44 years old
"""
answer = 'john' in some_string.lower() #naxodit Johna v peremennoi
answer2 = 'john' not in some_string.lower()
#
print(answer)
print(answer2)


print(some_string)
print("John" .lower()) #delayet ves text malenkyim
print("John" .upper()) #delayet ves text bolschim
print("John" .capitalize()) #delayet perviyi symbol zaglyavnim

print(len(some_string)) #vichislayet kolichestvo symbols

second_string = "I love Python"
print(second_string.title()) #delayet vse zaglavnim

some_string = "i@love@python"
some_string_list = some_string.split("@") #razbivaet vse na otdelnue slova v kavichkax
print(some_string_list)

print(' '.join(some_string_list)) #sobiraet elementi is massiva v odny strochky

some_string = '                                             some string                                          '
print(some_string.strip()) #ybiraet lishnie elementi

some_string = 'i love PHP, and php is the best'
print(some_string.lower().replace("php", "python")) #menyet elementi mestami

import math #matemticheskaya bibleoteka
print(math.pi)
print(math.floor(3.5)) #okruglyaet v bolshyy storony
print(math.ceil(3.5)) #okruglyaet v menshyy storony
print(math.sqrt(25)) #beret kvadratnii koren iz chisla
#
# print(0.1 + 0.2)
#
import decimal #bibleoteka dlya podsheta deneg
print(decimal.Decimal('0.1') + decimal.Decimal('0.2'))
#
print("hello" == "hello") #ravno li proverka na ravenstvo
print("hello" != "hello") #ne ravno li proverka na ne ravenstvo

# #and i sleva i sprava
#
print(True and True) #= true
print(False and True) #= false
print(True and False) #= false
print(False and False ) #= false
#
# #or s odnoi iz lubix storon
#
print(True or True) #= true
print(False or True) #= true
print(True or False) #= true
print(False or False) #= false

name = "Bobby"
age = 21

if name == "Bobby" and age <= 20:
    print("legit for aclohol")
else:
    print("not legit for aclohol")

number = int(input("Enter a number: "))

if number >= 0:
    print("Positive number")
else:
    print("Negative number")
print(result)

result = "positive" if number >= 0 else "negative"
print(result)

result = "positive" if number > 0 else "negative" if number < 0 else "zero"
print(result)

import random
print(random.random()) #clychainoe chislo ot 0 do 1
print(random.randint(1, 10)) #clychainoe chislo v diapasone
print(random.choice('python')) #vibrat 1 slychaini symbol iz ykazannoi stroki ili iz spiska elementov



user_nums = []

while True:
    user_input = input("Enter numbers: ")

    if user_input == "end":
        total = 0

        for num in user_nums:
            total = total + num

        if len(user_nums) > 0:
            average = total / len(user_nums)
        else:
            average = 0

        print("You entered:", ", ".join(str(num) for num in user_nums))
        print("Total:", total)
        print("Average:", average)
        break

    number = int(user_input)
    user_nums.append(number)

    task4.py