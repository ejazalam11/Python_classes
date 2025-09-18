# Function to input a 3x3 matrix
def input_matrix(name):
    print(f"Enter elements of {name} (row by row):")
    matrix = []
    for i in range(3):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        matrix.append(row)
    return matrix

# Function for matrix addition
def add_matrices(A, B):
    result = [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
    return result

# Function for matrix multiplication
def multiply_matrices(A, B):
    result = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += A[i][k] * B[k][j]
    return result

# Function to display matrix neatly
def display_matrix(M, name):
    print(f"\n{name}:")
    for row in M:
        print(row)

# ---- Main Program ----
print("Matrix Operations (3x3)")

A = input_matrix("Matrix A")
B = input_matrix("Matrix B")

# Perform operations
sum_matrix = add_matrices(A, B)
product_matrix = multiply_matrices(A, B)

# Display results
display_matrix(A, "Matrix A")
display_matrix(B, "Matrix B")
display_matrix(sum_matrix, "A + B (Addition)")
display_matrix(product_matrix, "A x B (Multiplication)")
