from demo.automation.findip import calltofunction

string = "My name is Avneesh"

def reversestring(string):
    list = string.split(" ")
    print(list[::-1])
    # for x in range(len(list),-1,-1):
    #     print(list[x])
    
calltofunction(string)

reversestring(string)
# test = "hello"

# for x in reversed(test):
#     print(x)

# for x in range(len(test)-1, -1,-1):
#     print(test(x))

test1 = "anagram"
test2 = "nagaram"

if( sorted(test1) == sorted(test2)):
    print("Valid anagram")
else:
    print("Not Anagram")

s = "A man, a plan, a canal: Panama"
s2 = "malayalam"
k = s2[::-1]
print(k)
if k == s2:
    print(" Valid palindrom")


# print("Enter your name")
# name = input()
# print("Hello {name}")
