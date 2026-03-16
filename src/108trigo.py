import sys
import math

def usage():
    with open('README/usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def parse_number(input):
    parts = input.split(' ')
    array = []
    for part in parts:
        array.append(float(part))
    return array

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
