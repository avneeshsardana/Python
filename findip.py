

import re
txt = "The rain in Brampton"
number_txt = "my dob is 123"

# x = re.search("v1",txt)
# y = re.findall('\d',number_txt)
# if x:
#   print("YES! We have a match!")
# else:
#   print("No match")

# print(y)


nums = [1,2,3,1]

def check_duplicate(nums):
    for x in range(len(nums)):
        for y in range(x+1, len(nums)):
            if nums[x] == nums[y]:
                return True
    return False

print(set(nums))

def check_duplicate(nums):
    return (len(nums) != len(set(nums)))

def calltofunction(value):
    print(" Call from another function ", value)
        

if check_duplicate(nums):
    print("Duplicate found")
else:
    print("No duplicate found")


list = [0,1,0,3,12]

last_non_zero = 0

for i in range(len(list)):
    if list[i] != 0:
        list[last_non_zero] = list[i]
        last_non_zero +=1

for x in range(last_non_zero, len(list)):
    list[x] = 0
print(list)

subject = ("The IPV4 address of Port A is :257.120.223.13 . "
           "And the IPV6 address "
           "is:fffe:3465:efab:23fe:2235:6565:aaab:0001")

pattern_ipv4 = r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\b'
ip_address = re.findall(pattern_ipv4,subject)
for addr in ip_address:
    print(addr)

  
        
        





