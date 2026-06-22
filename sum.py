# a = 15
# b = 12
# sum = a + b
# print("The sum of", a, "and", b, "is", sum)

#palindrome

# mystring = "malayalam"

# reverse the string
reverse_string = mystring[::-1]
if mystring == reverse_string:
    print(mystring, "is a palindrome")
else:    print(mystring, "is not a palindrome") 

# Anagram

text1 = "listen"
text2 = "silent"

if(sorted(text1) == sorted(text2)):
    print(text1, "and", text2, "are anagrams")
else:
    print(text1, "and", text2, "are not anagrams")

# #factorial

def factorial(s):
 if s == 0:
  return 1
 else:
  return s*factorial(s-1)

num =6
print("The factorial of", num, "is", factorial(num))

# maximum number in a list
mylist = [101, 62, 66, 45, 99, 18, 266, 18]

max = mylist[0]
for i in mylist:
    if(i > max):
        max = i
print("The maximum number in the list is", max)

num = 5


for i in range(1,11):
 print(num, "x", i, "=", num*i)

def convertKilometersToMiles(kilometers):
    miles = kilometers * 0.621371
    return miles
kilometers = float(input("Enter distance in kilometers: "))
miles = convertKilometersToMiles(kilometers)
print(f"{kilometers} kilometers is equal to {miles} miles.")


num = 234
count = 0

# while num > 0:
#     count += 1
#     num = num // 10
# print("The number of digits in the number is:", count)


print("reverse of the number is:", str(num)[::-1])
