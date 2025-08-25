# even_list = []
#
# first_number = int(input("Please enter first number: "))
# second_number = int(input("Please enter second number: "))
#
# if first_number > second_number:
#     first_number, second_number = second_number, first_number
#
# if first_number % 2 != 0:
#     first_number += 1
#
# while first_number <= second_number:
#     # if first_number % 2 == 0:
#     #     even_list.append(first_number)
#
#     even_list.append(first_number)
#     first_number += 2
#
# print(even_list)

# +, -, *, /, //, **, %


odd_list = []

first_number = int(input("Please enter first number: "))
second_number = int(input("Please enter second number: "))

if first_number > second_number:
    first_number, second_number = second_number, first_number

if first_number % 2 == 0:
    first_number += 1

for number in range(first_number, second_number + 1, 2):
    odd_list.append(number)

# for number in range(first_number, second_number + 1):
#     if number % 2 != 0:
#         odd_list.append(number)

print(odd_list)
