# # имя_переменной = значение переменной
#
#
# name = "John"
# # interpreter - интерпритатор
# # compiler - компилятор
#
#
#
# first_num = int(input("Enter first number: "))
# second_num = int(input("Enter second number: "))
#
# add_result = first_num + second_num
# sub_result = first_num - second_num
# mul_result = first_num * second_num
# div_result = first_num / second_num
#
# true_div_result = first_num // second_num #deleniyie bez ostatka
# mod_result = first_num % second_num #ostatok ot deleniya (vse cifri posle tochki, vse desyatiyie i prochie doli
#
# grade_result_1 = first_num ** 2 #vozvedeniyie v stepen
# grade_result_2 = pow(first_num, 2) #pow - function vozvedeniya v stepen, 1 chislo - eto samo chislo,2 chislo - stepen
#
# print(f'SUM = {add_result}')
# print(f'SUB = {sub_result}')
# print(f'MUL = {mul_result}')
# print(f'DIV = {div_result}')
#
# print(f'TRUEDIV = {true_div_result}')
# print(f'MOD = {mod_result}')
#
# print(f'GRADE = {grade_result_1}')
# print(f'GRADE = {grade_result_2}')

# print(round(2.5)) #okrygleniye

#definition
# def sum_numbers():
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: ")) #konec funkcii
#
#     result = num1 + num2
#
#     print(result)
#     return result #zakrytiye programmi
#
# sum_numbers()

# def sum_numbers(): #funkcii nazivaytsya glagolami
#     num1 = (input("Enter first number: "))
#     num2 = (input("Enter second number: ")) #konec funkcii
#
#     int_num1 = int(num1)
#     int_num2 = int(num2)
#
#     result = int_num1 + int_num2
#
#     return result #zakrytiye programmi (peremennaya v funkcii est i rabotaet tolko v funkcii)
#
# print(sum_numbers())
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

c = input("Enter operator (+ | - | * | / ): ")

# == #sravneniye
# if #esli
# elif - else if #ili esli
# else #v lubom drygom sclychae

def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return f"You cannot divide by zero"
        return a / b
    else:
        return f"Wrong operator: {operator}"

print(calculator(a=num1, b=num2, operator=c))