# # exercise2
#
# myList = [76, 92.3, "hello", True, 4,76]
# myList.append("apple")
# myList.append(76)
# myList.insert(3,"cat")
# myList.insert(0,99)
# print(myList)
# print(myList.index("hello"))
# print(myList.count(76))
# myList.remove(76)
# print(myList)
# myList.pop(4)
# print(myList)


# #exercise2
# def sum_of_squares(xs):
#     sum = 0
#     for i in xs:
#         sum += i**2
#     return sum
#
# x = [2, 3, 4]
# print(sum_of_squares(x))
#


# # exercise3
# def sum_even(x):
#     sum = 0
#     for i in x:
#         if i % 2 ==0:
#             sum += i
#     return sum
# k = [2,3,4,5,6]
# print(sum_even(k))

# # exercise4
# def count_five_letter(words):
#     counter = 0
#     for word in words:
#         if len(word) == 5:
#             counter += 1
#     return counter
# myList = ["hello", "world","easy","python","snake"]
# print(count_five_letter(myList))

# # exercise5
# def sum_up_to_even(x):
#     sum = 0
#     for i in x:
#         if i % 2 == 0:
#             return sum
#         else:
#             sum += i
#
# The_List = [3,5,7,1,4,9]
# print(sum_up_to_even(The_List))

# # exercise6
# def count_up_to_sam(x):
#     count = 0
#     for i in x:
#         if i == "sam":
#             count += 1
#             return count
#         else:
#             count = count+1
#
# myList=["pen","eraser","compute","computer",76,98,True,"sam","not","in","my","count"]
# print(count_up_to_sam(myList))

# # exercise7
# def replace(s, old, new):
#     return s.replace(old,new)
#
# s = "selam nasılsın ben kötüyüm"
#
# def testme(actual, expected):
#     if actual == expected:
#         print("PASSED")
#     else:
#         print("FALSE")
# testme(replace(s,"kötüyüm","iyiyim"),"selam nasılsın ben iyiyim")


# # exercise7_class
# def repleace(s,old,new):
#     pieces = s.split(old)
#     return new.join(pieces)
#
# def test(actual,expected):
#     if actual == expected:
#         print("PASSED")
#     else:
#         print("FAULT")
#
# string= "I love spom! Spom is my favorite food. Spom, spom , spom yum"
# test(repleace(string,"om","am"),"I love spam! Spam is my favorite food. Spam, spam , spam yum")

# #exercise8
# def max(x):
#     the_max=0
#     for i in x:
#         if i >= the_max:
#             the_max=i
#     return the_max
# the_list = [1,12,45,6,7,8,90,23]
# print(max(the_list))
