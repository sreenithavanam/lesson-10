# take input from the user
num = int(input("Enter a number:"))

#initialize sum
sum = 0

# to find the sum of the cude for each digit
temp = num
while temp>0:
    digit = temp%10
    sum += digit**3
    temp //= 10

#display the result
if num == sum:
    print(num,"is an ArmStrong number")
else:
    print(num,"is not a ArmStrong number")
    

