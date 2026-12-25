# def divide(a,b):
#     try:
#         print("Program is starting")
#         result = a/b
#         print(result)
#     except ZeroDivisionError:
#         print("Division by zero")
#
# divide(2,0)
# divide(2,1)
#
# def readposint():
#     while True:
#         text = input("Enter a positive integer:")
#         try:
#             num = int(text)
#             if num >= 0:
#                 return num
#             else:
#                 print(num,"is not a positive integer")
#         except ValueError:
#             print(text,"is not an integer,try again")
#
# number = readposint()
#
# print("The number you entered",number)

# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             return a + b
#         elif op == "-":
#             return a - b
#         elif op == "*":
#             return a * b
#         elif op == "/":
#             return a / b
#         else:
#             return "Bilinmeyen işlem"
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return "You can't divide by zero"
#
# while True:
#     text = input("Operation (To quit the program press q): )")
#     if text == "q":
#         break
#     print(calculate(text))
#
# def process(data, index):
#     try:
#         value = data[index]
#         result = 100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you can't divide by zero")
#     else:
#         print("result",result)
#     finally:
#         print("The process end")
#
# nums = [4,0,5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# def totalCost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total = total + prices[item] * quantity
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("The item is not found")
#     return total
# print("Total cost is:",totalCost(prices,cart))




