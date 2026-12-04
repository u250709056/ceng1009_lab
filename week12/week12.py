## exercise1

# list1 = [1,2,3,4]
# list2 = ["Red","Green","Black"]
#
# def combine_list(l1,l2):
#     combined = l1 + l2
#     print (combined)
#
# combine_list(list1,list2)


# #exercise2
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
#
# def ishere(l1,l2):
#     for i in l1:
#         if i in l2:
#             print(i)
#
# ishere(list_a,list_b)

# #exercise3
#
# a = input("Please give me a list:")
# lista=[]
# for i in a:
#     lista.append(i)
#
# def checkpalindrome(l):
#     checklist = []
#     for i in l:
#         checklist=[i] + checklist
#     if checklist == l:
#         print("Palindrome")
#         print(checklist)
#     else:
#         print("Not Palindrome")
#         print(checklist)
#
#
# checkpalindrome(lista)
#
# #exrcise4
#
# def second_largest(lst):
#     lst.remove(max(lst))
#     b=max(lst)
#     return b
#
# print(second_largest([1,2,3,4,5]))


# #exrcise5
#
# def filter_range(lst):
#     newlist=[]
#     for i in lst:
#         if i>=10 and i<=50:
#             newlist.append(i)
#     newlist.sort()
#     return newlist
# print(filter_range([1,5,9,11,10,21,30,51,50,49]))
