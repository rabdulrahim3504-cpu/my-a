# Program to check if a number is palindrome
num = int(input("Enter a number: "))
original = num
reversed_num = 0

# Reverse the number
while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num = num // 10

# Check if palindrome
if original == reversed_num:
    print(f"{original} is a PALINDROME.")
else:
    print(f"{original} is NOT a palindrome.")