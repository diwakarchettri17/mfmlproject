def gaussian_elimination_ref(A):
    rows = len(A)
    cols = len(A[0])
    pivot_row = 0

    for col in range(cols - 1):
        pivot = None
        for r in range(pivot_row, rows):
            if A[r][col] != 0:
                pivot = r
                break

        if pivot is None:
            continue

        A[pivot_row], A[pivot] = A[pivot], A[pivot_row]
        pivot_value = A[pivot_row][col]
        A[pivot_row] = [x / pivot_value for x in A[pivot_row]]

        for r in range(pivot_row + 1, rows):
            factor = A[r][col]
            A[r] = [A[r][c] - factor * A[pivot_row][c] for c in range(cols)]

        pivot_row += 1

    return A


rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns (including augmented column): "))

A = []
print("Enter matrix row by row separated by spaces:")
for _ in range(rows):
    A.append(list(map(float, input().split())))

ref = gaussian_elimination_ref(A)

print("REF:")
for row in ref:
    print(row)
