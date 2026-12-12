#Looping(Patterns)-Pascal's Triangle Generator in Python
import math
rows = int(input())
for n in range(rows):
    print(" " * (rows - n - 1), end="")
    for k in range(n + 1):
        val = math.comb(n, k)
        print(val, end=" ")
    print()  
