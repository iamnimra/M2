# take input from the user
num = int(input("Enter a number: "))

# initialize sum
sum = 0

# find the sum of the cube of each digit #153 =1,5,3 1+125+27=153
temp = num
while temp > 0:
    digit = temp % 10
    sum = sum + digit ** 3 #27+125+153
    temp //= 10 #15,1

# display the result
if num == sum:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
