import random
import math

def generated_prices(user_input):
    return [random.uniform(65.0, 70.0) for _ in range(user_input)]

user_input = int(input("Enter number of days: "))

first_exchange = generated_prices(user_input)
second_exchange = generated_prices(user_input)
third_exchange = generated_prices(user_input)

plused_list = first_exchange + second_exchange + third_exchange
sum_lists = math.fsum(plused_list)
average_num = sum_lists / len(plused_list)

print("Generated prices: ")
print(f"Exchange 1: {first_exchange}")
print(f"Exchange 2: {second_exchange}")
print(f"Exchange 3: {third_exchange}")

print(f"\nAverage price: {average_num:.5f}")
