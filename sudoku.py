import numpy as np

def solsudoku(A):
    sol=A
    for i in range(9):
        for j in range(9):
            if A[i][j] == 0:
                for num in range(1, 10):
                    for k in range(9):                        
                        if A[i][k] != num:
                            sol[i][j] = num
                        else:
                            sol[i][j] = 0
                            break
                        if A[k][j] != num:
                            sol[i][j] = num
                        else:
                            sol[i][j] = 0
                            break
                    if i in range(3):
                        if j in range(3):
                            for a in range(3):
                                for b in range(3):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(3, 6):
                            for a in range(3):
                                for b in range(3, 6):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(6, 9):
                            for a in range(3):
                                for b in range(6, 9):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                    if i in range(3, 6):
                        if j in range(3):
                            for a in range(3, 6):
                                for b in range(3):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(3, 6):
                            for a in range(3, 6):
                                for b in range(3, 6):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(6, 9):
                            for a in range(3, 6):
                                for b in range(6, 9):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                    if i in range(6, 9):
                        if j in range(3):
                            for a in range(6, 9):
                                for b in range(3):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(3, 6):
                            for a in range(6, 9):
                                for b in range(3, 6):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break
                        if j in range(6, 9):
                            for a in range(6, 9):
                                for b in range(6, 9):
                                    if A[a][b] != num:
                                        sol[i][j] = num
                                    else:
                                        sol[i][j] = 0
                                        break
                                else:
                                    continue
                                break

    return sol
