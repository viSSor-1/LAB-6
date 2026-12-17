
def add_matrices(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        print("Ошибка сложения")
        return None

    rows, cols = len(a), len(a[0])
    result = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            result[i][j] = a[i][j] + b[i][j]
    return result


def sub_matrices(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        print("Ошибка вычитания")
        return None

    rows, cols = len(a), len(a[0])
    result = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            result[i][j] = a[i][j] - b[i][j]
    return result


def mul_matrices(a, b):
    if len(a[0]) != len(b):
        print("Ошибка умножения")
        return None

    rows_a = len(a)
    cols_b = len(b[0])
    result = [[0] * cols_b for _ in range(rows_a)]
    
    cols_a = len(a[0])
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]
    return result