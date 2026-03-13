# # for i in range(1, 6):
# #     if i == 3:
# #         continue
# #     print(i, " " ,6-i)
# ____________________________________print 2 columns 1 2 4 5, 5 4 2 1 ____________________________

# i = 1
# while i<=5: #1 = 5
#     print(i)
#     i = i+1
#______________________syntax____________


# username = '' 
# password = ''
# while username != "tanvi" and password != "hello" :
#     username = input ("Enter username :")
#     password = input ("Enter password:")
#     print("password and id successful") 
#___________________________username and password_____________________

# n=int(input("Enter number:"))
# sum=0
# i=1
# while i<=n :
#     sum = sum+i
#     i = i+1
# print("the sum of first",n,"numbers is :",sum)
#_______________________two numbers and there sum ____________________


# text = "prashant"

# result = ""

# for ch in text:
#     if ch not in result:
#         result = result + ch

# print("String after removing duplicates:", result)

# alternative program 
# name = "prashant"
# newname = " " #p
# for i in name : #i=1:p
#     if i not in newname:
#         newname +=i
# print(name)
# print(newname)

# #now to reverse a string

# name = "prashant"
# rev = ""

# for i in name:
#     rev = i + rev

# print("Original:", name)
# print("Reversed:", rev)

#_____________reverse and duplicate_____________

# mycart=[10,20,200,300,800,60,700]
# for i in mycart:
#     if i>400:
#         print("this is my purchased cart items")
#         continue
#     print(i)
# _______________________cart purchase____________

# name = input("Enter a string: ")
# if name ==name[::-1]:
#     print("palindorme string")
# else: 
#     print("not palindorme")
# ______________________palindorme________________

# str1 = "listen"
# str2 = "silent"

# if sorted(str1) == sorted(str2):
#     print("Anagram")
# else:
#     print("Not Anagram")
# ____________anagram__________

# mydict ={
#     "name" : "alice",
#     "age": "30",
# }
# del mydict["age"]
# print (mydict)
## 3rd question

# mydict = {
#     "name": "alice",
#     "age": "30"
# }
# key = "age"
# if key in mydict:
#     print("Key exists")
# else:
#     print("Key does not exist")
#4th question


# mydict = {
#     "name": "alice",
#     "age": "30",
#     "city": "Delhi"
# }
# for key, value in mydict.items():
#     print(key, value)
#_______________5th question______________

# for i in range(1,4):
#     for j in range(1,4):
#         if i == 1:
#             print(j," ",end="")
#         else:
#             print(i-1," ", end="")
#     print()
# ________________concatinate________

# n=int(input("Enter the number of rows:"))
# for i in range (1,n+1):
#     for j in range(1,n+1):
#         print(chr(64+i),end=" ")
#         print()
# __________number of rows ASCII_____________

# n=int(input("Enter the number of rows:"))
# for i in range (1,n+1):
#      for j in range(1,n+1):
#          print(n+1-i,end=" ")
#          print()
# _______________number of rows (number)_________________ 


n=int(input("Enter the number of rows:"))
for i in range (1,n+1):
     for j in range(1,n+2-i):
         print("*",end=" ")
         print()
