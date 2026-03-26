import math
import sys

EPSILON = 0.0000001

def usage():
    with open("README/usage.txt", "r") as file:
        print(file.read(), file=sys.stderr)

def fail():
    usage()
    sys.exit(84)

def identity(size):
    return [[1.0 if i == j else 0.0 for j in range(size)] for i in range(size)]

def matrix_add(a, b):
    size = len(a)
    return [[a[i][j] + b[i][j] for j in range(size)] for i in range(size)]

def matrix_scalar_mul(matrix, scalar):
    return [[value * scalar for value in row] for row in matrix]

def matrix_mul(a, b):
    size = len(a)
    result = [[0.0 for _ in range(size)] for _ in range(size)]
    for i in range(size):
        for k in range(size):
            aik = a[i][k]
            for j in range(size):
                result[i][j] += aik * b[k][j]
    return result

def max_abs_value(matrix):
    return max(abs(value) for row in matrix for value in row)

def build_matrix(values):
    size = int(math.isqrt(len(values)))
    if size * size != len(values):
        return None
    it = iter(values)
    return [[next(it) for _ in range(size)] for _ in range(size)]

def _two_powers(power, matrix):
    return matrix_mul(matrix_mul(power, matrix), matrix)

def _series(matrix, power, result, step, with_sign):
    factorial, n, sign = 1, 1, -1
    while True:
        power, factorial = step(power, matrix, factorial, n)
        coef = (sign if with_sign else 1.0) / factorial
        term = matrix_scalar_mul(power, coef)
        if max_abs_value(term) < EPSILON:
            break
        result = matrix_add(result, term)
        sign *= -1
        n += 1
    return result

def _step_even(power, matrix, factorial, n):
    return _two_powers(power, matrix), factorial * (2 * n - 1) * (2 * n)

def _step_odd(power, matrix, factorial, n):
    return _two_powers(power, matrix), factorial * (2 * n) * (2 * n + 1)

def _step_exp(power, matrix, factorial, n):
    return matrix_mul(power, matrix), factorial * n

def matrix_exp(matrix):
    size = len(matrix)
    base = identity(size)
    return _series(matrix, base, base, _step_exp, with_sign=False)

def matrix_cos(matrix):
    size = len(matrix)
    base = identity(size)
    return _series(matrix, base, base, _step_even, with_sign=True)

def matrix_cosh(matrix):
    size = len(matrix)
    base = identity(size)
    return _series(matrix, base, base, _step_even, with_sign=False)

def matrix_sin(matrix):
    base = matrix_scalar_mul(matrix, 1.0)
    return _series(matrix, base, base, _step_odd, with_sign=True)

def matrix_sinh(matrix):
    base = matrix_scalar_mul(matrix, 1.0)
    return _series(matrix, base, base, _step_odd, with_sign=False)

def format_row(row):
    formatted = []
    for value in row:
        if abs(value) < 0.0000001:
            value = 0.0
        formatted.append(f"{value:.2f}")
    return "\t".join(formatted)

def print_matrix(matrix):
    for row in matrix:
        print(format_row(row))

def compute(fun, matrix):
    operations = {
        "EXP": matrix_exp,
        "COS": matrix_cos,
        "SIN": matrix_sin,
        "COSH": matrix_cosh,
        "SINH": matrix_sinh,
    }
    if fun not in operations:
        return None
    return operations[fun](matrix)

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        usage()
        exit(0)
    if len(sys.argv) < 3:
        fail()
    fun = sys.argv[1]
    try:
        values = [float(arg) for arg in sys.argv[2:]]
    except ValueError:
        fail()
    matrix = build_matrix(values)
    if matrix is None:
        fail()
    result = compute(fun, matrix)
    if result is None:
        fail()
    print_matrix(result)
    exit(0)

main()
