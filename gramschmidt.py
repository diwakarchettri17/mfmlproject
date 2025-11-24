import math

def dot(u, v):
    return sum(u[i] * v[i] for i in range(len(u)))

def scalar_mult(a, v):
    return [a * x for x in v]

def vector_sub(u, v):
    return [u[i] - v[i] for i in range(len(u))]

def norm(v):
    return math.sqrt(dot(v, v))

def gram_schmidt(A):
    m = len(A)
    n = len(A[0])
    Q = [[0]*n for _ in range(m)]
    u = [[0]*n for _ in range(m)]

    for j in range(n):
        col = [A[i][j] for i in range(m)]
        for k in range(j):
            proj = scalar_mult(dot(col, [Q[i][k] for i in range(m)]), [Q[i][k] for i in range(m)])
            col = vector_sub(col, proj)
        norm_val = norm(col)
        for i in range(m):
            Q[i][j] = col[i] / norm_val
    return Q


m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))
A = [list(map(float, input().split())) for _ in range(m)]

Q = gram_schmidt(A)

print("Q matrix:")
for row in Q:
    print(row)
