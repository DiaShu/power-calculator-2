n1 = int(input("please enter the base number here"))
n2 = int(input("please enter the exponent here "))

result = 1
for i in range(n2):
    result = result * n1

print(result)
