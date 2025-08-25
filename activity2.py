#Finding GCD/HCF of two numbers using Euclidean Algorithm

small_num = int(input("Enter a small number: "))
large_num = int(input("Enter a large number: "))

#Using Eucliden Algorithms
while (small_num):
    temp = small_num
    small_num = large_num % small_num
    large_num = temp

print("GCD/HCF is: ", large_num)