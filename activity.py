# Check if a number is palindrome or not

number = int(input("Enter a number: "))

num = number
rever_num = 0

#we can use for loop; for i in range(len(str(number))) ; but it is not a good practice to convert int to str
while num > 0:
    digit = num % 10
    rever_num = rever_num * 10 + digit
    num = num // 10

if number == rever_num:
    print(number," is a palindrome.")
else:
    print(number," is not a palindrome.")

