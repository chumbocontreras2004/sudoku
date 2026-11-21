import numpy as np


def solsudokulog(A):
    for n in range(200):
        posib = np.zeros((9, 9, 10))
        r = 0
        for i in range(9):
            for j in range(9):
                if A[i, j] == 0:
                    r += 1
                    k = 0  # <-- Movido fuera del bucle 'num'
                    for num in range(1, 10):
                        if (
                            num in A[i, :]
                            or num in A[:, j]
                            or num
                            in A[
                                i // 3 * 3 : i // 3 * 3 + 3, j // 3 * 3 : j // 3 * 3 + 3
                            ]
                        ):
                            continue
                        else:
                            A[i, j] = num
                            posib[i, j, k] = num
                            k += 1
                    if k == 1:
                        posib[i, j, :] = 0
                        continue
                    else:
                        A[i, j] = 0
        for i in range(9):
            for j in range(9): 
                if A[i, j] == 0:          
                    for l in range(9):  # <-- Condición movida a un if
                        if l != j:
                            if (
                                posib[i, j, :] == posib[i, l, :]
                            ).all() and np.count_nonzero(posib[i, j, :]) == 2:
                                for y in range(9):
                                    if y != j and y != l:
                                        posib[
                                            i, y, posib[i, y] == posib[i, j, 0]
                                        ] = 0
                                        posib[
                                            i, y, posib[i, y] == posib[i, j, 1]
                                        ] = 0
                    for l in range(9):  # <-- Condición movida a un if
                        if l != i:
                            if (
                                posib[i, j, :] == posib[l, j, :]
                            ).all() and np.count_nonzero(posib[i, j, :]) == 2:
                                for y in range(9):  # <-- Condición movida a un if
                                    if y != i and y != l:
                                        posib[
                                            y, j, posib[y, j] == posib[i, j, 0]
                                        ] = 0
                                        posib[
                                            y, j, posib[y, j] == posib[i, j, 1]
                                        ] = 0
                                        posib[y, j, posib[y, j] == posib[i, j, 0]] = 0
                                        posib[y, j, posib[y, j] == posib[i, j, 1]] = 0
                    if np.count_nonzero(posib[i, j,:]) == 1:
                        A[i, j] = posib[i, j, posib[i, j, :] != 0][0]
                        posib[i, j, :] = 0
                        continue
        if r == 0:
            break

    return A  # <-- Sacado del bucle 'for n'


A = np.array([
    [1, 0, 0, 0, 0, 7, 0, 9, 0],
    [0, 3, 0, 0, 2, 0, 0, 0, 8],
    [0, 0, 9, 6, 0, 0, 5, 0, 0],
    [0, 0, 5, 3, 0, 0, 9, 0, 0],
    [0, 1, 0, 0, 8, 0, 0, 0, 2],
    [6, 0, 0, 0, 0, 4, 0, 0, 0],
    [3, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 4, 0, 0, 0, 0, 0, 0, 7],
    [0, 0, 7, 0, 0, 0, 3, 0, 0]
])

print(solsudokulog(A))