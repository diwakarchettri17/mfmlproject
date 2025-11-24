import math

def cholesky_decomposition(A):
    n = len(A)
    L = [[0.0]*n for _ in range(n)]

    for i in range(n):
        for j in range(i+1):
            s = sum(L[i][k] * L[j][k] for k in range(j))
            val = A[i][i] - s if i == j else (A[i][j] - s) / L[j][j]

            if i == j:
                if val <= 0:
                    raise ValueError("Matrix is not positive definite.")
                L[i][j] = math.sqrt(val)
            else:
                L[i][j] = val

    return L


n = int(input("Enter matrix size n: "))
A = [list(map(float, input().split())) for _ in range(n)]

L = cholesky_decomposition(A)

print("L matrix:")
for row in L:
    print(row)
