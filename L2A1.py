# input an integer value
n = int(input("Enter the number whose sum you want to find: ")) #5

sum = 0

# Iterates from 1 to n
for i in range(1, n + 1): 
    sum = sum + i
    #0+1=1
    #1+2=3
    #3+3=6
    #6+4=10
    #10+5=15
    

print("\nSum =", sum)
