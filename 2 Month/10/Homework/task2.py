a = int(input("Enter the a number: "))
b = int(input("Enter the b number: "))
c = int(input("Enter the c number: "))

def math_operation(a, b, c):
    sub_result = a - c
    result = b * sub_result

    if result < 0:
        print("Your result is a negative number")
    return result


print(math_operation(a, b, c))