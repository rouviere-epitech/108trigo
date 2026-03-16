import sys
import math

def usage():
    with open('README/usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def parsing():
    array = []
    for i in range(2, len(sys.argv)):
        array.append(float(sys.argv[i]))
    size = int(math.sqrt(len(array)))
    matrix = []
    index = 0
    for i in range(size):
        row = []
        for j in range(size):
            row.append(array[index])
            index += 1
        matrix.append(row)
    return matrix, size

def factorial(n):
    if (n == 0):
        return 1
    result = 1
    while (n > 0):
        result = result * n
        n = n - 1
    return result

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        return usage()
    if (sys.argv[1] == "COS"):
        result = 
    if (sys.argv[1] == "EXP"):
        result = 
    if (sys.argv[1] == "SINH"):
        result = 

main()
