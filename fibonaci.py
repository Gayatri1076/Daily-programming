n = int(input("Enter number of terms: "))

a = 4
b = 6

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b