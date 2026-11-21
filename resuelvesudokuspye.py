import numpy as np


def solsudokupye(A):
    posib = np.zeros((9, 9, 10))
    for i in range(9):
        for j in range(9):
            if A[i, j] == 0:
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
    def solver_anidado(A, posib):
        for i in range(9):
            for j in range(9):
                if A[i, j] == 0:
                    for num in posib[i,j,:]:
                        if num != 0:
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
                                B = solver_anidado(A, posib)
                                if B is not None:
                                    return B
                                else:
                                    A[i, j] = 0
                    return 
        return A
    
        
    return solver_anidado(A, posib)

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

print(solsudokupye(A))